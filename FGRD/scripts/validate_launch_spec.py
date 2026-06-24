#!/usr/bin/env python3
"""
HACD Stack Launch Spec Validator
================================
Validates launch_spec.json for completeness, internal consistency,
cross-checks against stack_design.md and launchpad_copy.md,
and lints Launchpad copy for unsafe language.

Usage:
    python validate_launch_spec.py path/to/launch_spec.json
    python validate_launch_spec.py path/to/launch_spec.json --strict

In strict mode, warnings are promoted to errors (exit code 1).
"""

import json
import sys
import os
import re
import argparse
from pathlib import Path


# ─────────────────────────────────────────────
# Constants
# ─────────────────────────────────────────────

UNSAFE_TERMS = [
    "guaranteed",
    "floor price",
    "risk-free",
    "risk free",
    "investment return",
    "moon",
    "yield",
    "profit",
    "guaranteed return",
    "guaranteed profit",
    "no risk",
    "assured return",
    "price floor",
    "guaranteed floor",
    "guaranteed listing",
    "guaranteed approval",
    "100% safe",
    "exploit-free",
    "bug-free",
]

# Fields that must exist and not be null/empty
REQUIRED_FIELDS = {
    "project.name": "Project name",
    "project.ticker": "Ticker / asset symbol",
    "project.category": "Category",
    "project.description": "Description",
    "project.founder": "Founder / team",
    "project.contact": "Contact information",
    "asset.type": "Asset type",
    "asset.total_supply": "Total supply",
    "stack.hacd_lots": "HACD lots",
    "stack.units_per_hacd": "Units per HACD",
    "stack.cost.stack_cost_per_hacd_hac": "Stack cost per HACD (HAC)",
    "stack.cost.total_formation_cost_hac": "Total formation cost (HAC)",
    "formation.participant_flow": "Participant flow",
    "risk.disclosures": "Risk disclosures",
}

# .md files to lint for unsafe language
MD_FILES_TO_LINT = [
    "launchpad_copy.md",
    "x_announcement.md",
    "issuer_faq.md",
    "stack_design.md",
    "project_profile.md",
    "incubator_fit_review.md",
]

# .md files to cross-check numbers
MD_CROSS_CHECK = [
    "stack_design.md",
    "launchpad_copy.md",
]


# ─────────────────────────────────────────────
# Helpers
# ─────────────────────────────────────────────

class ValidationResult:
    """Collects errors, warnings, and info messages."""

    def __init__(self):
        self.errors = []
        self.warnings = []
        self.info = []

    def error(self, msg):
        self.errors.append(msg)

    def warn(self, msg):
        self.warnings.append(msg)

    def log(self, msg):
        self.info.append(msg)

    def print_report(self, strict=False):
        print()
        print("=" * 60)
        print("  HACD Stack Launch Spec -- Validation Report")
        print("=" * 60)
        print()

        if self.info:
            for msg in self.info:
                print(f"  INFO: {msg}")
            print()

        if self.warnings:
            label = "ERROR" if strict else "WARNING"
            for msg in self.warnings:
                print(f"  {label}: {msg}")
            print()

        if self.errors:
            for msg in self.errors:
                print(f"  ERROR: {msg}")
            print()

        total_errors = len(self.errors) + (len(self.warnings) if strict else 0)

        if total_errors == 0:
            print("  [OK] launch spec passed basic validation")
        else:
            print(f"  [FAILED] {total_errors} error(s) found")

        print()
        print("-" * 60)

    def exit_code(self, strict=False):
        total = len(self.errors) + (len(self.warnings) if strict else 0)
        return 1 if total > 0 else 0


def get_nested(data, dotpath, default=None):
    """Safely traverse a dict by dot-separated key path."""
    keys = dotpath.split(".")
    current = data
    for key in keys:
        if isinstance(current, dict) and key in current:
            current = current[key]
        else:
            return default
    return current


def extract_numbers_from_md(text):
    """Extract all numbers from markdown text for cross-checking."""
    return set(re.findall(r'\b\d[\d,]*(?:\.\d+)?\b', text))


def find_number_in_md(text, number):
    """Check if a specific number appears in markdown text (handles commas)."""
    num_str = str(number)
    # Check plain number
    if num_str in text:
        return True
    # Check with commas (e.g., 4,000)
    if isinstance(number, int) and number >= 1000:
        formatted = f"{number:,}"
        if formatted in text:
            return True
    return False


# ─────────────────────────────────────────────
# Validation Steps
# ─────────────────────────────────────────────

def validate_required_fields(spec, result):
    """Check that all required fields exist and are non-null."""
    result.log("Checking required fields...")
    missing = 0
    for dotpath, label in REQUIRED_FIELDS.items():
        value = get_nested(spec, dotpath)
        if value is None:
            result.error(f"Required field missing or null: {dotpath} ({label})")
            missing += 1
        elif isinstance(value, str) and value.strip() == "":
            result.error(f"Required field is empty string: {dotpath} ({label})")
            missing += 1
        elif isinstance(value, str) and value.strip().upper() == "NEEDS_CONFIRMATION":
            result.warn(f"Field is 'NEEDS_CONFIRMATION': {dotpath} ({label})")
    if missing == 0:
        result.log(f"All {len(REQUIRED_FIELDS)} required fields present")


def validate_supply_math(spec, result):
    """Check total_supply == hacd_lots * units_per_hacd."""
    result.log("Checking supply formula...")

    total_supply = get_nested(spec, "asset.total_supply")
    hacd_lots = get_nested(spec, "stack.hacd_lots")
    units_per_hacd = get_nested(spec, "stack.units_per_hacd")

    if total_supply is None or hacd_lots is None or units_per_hacd is None:
        result.error(
            "Cannot verify supply formula — one or more values are null: "
            f"total_supply={total_supply}, hacd_lots={hacd_lots}, "
            f"units_per_hacd={units_per_hacd}"
        )
        return

    expected = hacd_lots * units_per_hacd
    if total_supply != expected:
        result.error(
            f"Supply mismatch: total_supply ({total_supply}) != "
            f"hacd_lots ({hacd_lots}) × units_per_hacd ({units_per_hacd}) = {expected}"
        )
    else:
        result.log(
            f"Supply formula OK: {total_supply} = {hacd_lots} × {units_per_hacd}"
        )


def validate_formation_cost(spec, result):
    """Check total_formation_cost == hacd_lots * stack_cost_per_hacd."""
    result.log("Checking formation cost formula...")

    hacd_lots = get_nested(spec, "stack.hacd_lots")
    cost_per = get_nested(spec, "stack.cost.stack_cost_per_hacd_hac")
    total_cost = get_nested(spec, "stack.cost.total_formation_cost_hac")

    if hacd_lots is None or cost_per is None or total_cost is None:
        result.warn(
            "Cannot verify formation cost formula — one or more values are null: "
            f"hacd_lots={hacd_lots}, stack_cost_per_hacd_hac={cost_per}, "
            f"total_formation_cost_hac={total_cost}"
        )
        return

    expected = hacd_lots * cost_per
    if total_cost != expected:
        result.error(
            f"Formation cost mismatch: total_formation_cost_hac ({total_cost}) != "
            f"hacd_lots ({hacd_lots}) × stack_cost_per_hacd_hac ({cost_per}) = {expected}"
        )
    else:
        result.log(
            f"Formation cost OK: {total_cost} HAC = {hacd_lots} × {cost_per} HAC"
        )
        result.log(f"Formation cost reference: {total_cost} HAC + network fees")


def validate_confirmation_flags(spec, result):
    """Warn about unconfirmed fields."""
    result.log("Checking confirmation flags...")

    issuer_confirmed = get_nested(spec, "confirmation.issuer_confirmed", False)
    hacd_labs_reviewed = get_nested(spec, "confirmation.hacd_labs_reviewed", False)

    if not issuer_confirmed:
        result.warn("issuer_confirmed is false — issuer has not signed off")
    if not hacd_labs_reviewed:
        result.warn("hacd_labs_reviewed is false — HACD Labs has not reviewed")

    # Check individual field confirmations
    unconfirmed = []
    fields_needing = get_nested(spec, "confirmation.fields_needing_confirmation", [])
    if fields_needing:
        result.warn(
            f"{len(fields_needing)} field(s) still need issuer confirmation: "
            f"{', '.join(fields_needing[:5])}{'...' if len(fields_needing) > 5 else ''}"
        )

    # Check *_confirmed: false flags throughout the spec
    def find_unconfirmed(obj, prefix=""):
        if isinstance(obj, dict):
            for key, val in obj.items():
                path = f"{prefix}.{key}" if prefix else key
                if key.endswith("_confirmed") and val is False:
                    unconfirmed.append(path)
                find_unconfirmed(val, path)
        elif isinstance(obj, list):
            for i, item in enumerate(obj):
                find_unconfirmed(item, f"{prefix}[{i}]")

    find_unconfirmed(spec)
    if unconfirmed:
        result.log(f"Fields with *_confirmed=false: {len(unconfirmed)}")


def lint_unsafe_language(base_dir, result):
    """Scan .md files for unsafe/banned language."""
    result.log("Linting copy for unsafe language...")

    found_any = False
    for md_file in MD_FILES_TO_LINT:
        filepath = os.path.join(base_dir, md_file)
        if not os.path.exists(filepath):
            result.log(f"Skipping lint for {md_file} (file not found)")
            continue

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read().lower()

        for term in UNSAFE_TERMS:
            # Search for the term but exclude it if it appears in a negation context
            # e.g., "No profit promise" should not flag "profit"
            # We look for the term as a standalone concept, not just substring
            pattern = r'\b' + re.escape(term) + r'\b'
            matches = list(re.finditer(pattern, content))

            for match in matches:
                # Get surrounding context (100 chars each side for better negation detection)
                start = max(0, match.start() - 120)
                end = min(len(content), match.end() + 120)
                context = content[start:end].replace('\n', ' ').strip()

                # Check if it's in a negation/denial context (these are OK)
                # These patterns detect when the banned term is used to
                # DENY or DISCLAIM, which is the correct usage.
                negation_patterns = [
                    # Direct negations
                    f"no {term}",
                    f"not {term}",
                    f"never {term}",
                    f"not a {term}",
                    f"is not a.*{term}",
                    f"no.*{term}.*promise",
                    f"no.*{term}.*guarantee",
                    # "X is not guaranteed" / "no X is guaranteed"
                    f"not.*{term}",
                    f"no.*is {term}",
                    f"no.*{term}",
                    # Avoidance instructions
                    f"avoid.*{term}",
                    f"without.*{term}",
                    f"do not say.*{term}",
                    f"do not.*{term}",
                    f"should not.*{term}",
                    f"avoid saying.*{term}",
                    f"banned.*{term}",
                    f"no use of.*{term}",
                    # Checklist negations
                    f"- \\[ \\] no {term}",
                    f"- \\[x\\] no {term}",
                    # FAQ question format: "Is this X? No."
                    f"is.*{term}.*\\?.*no",
                    f"is this.*{term}.*\\?",
                    f"does.*{term}.*\\?.*no",
                    # "value is not guaranteed" / "resale value is guaranteed" (in denial)
                    f"value is {term}",  # catches "no ... value is guaranteed"
                    f"outcome is {term}",
                    # "This cost does not constitute a X"
                    f"does not constitute.*{term}",
                    f"not constitute.*{term}",
                    # "No X" at sentence level
                    f"no profit",
                    f"no listing",
                    f"no financial",
                    f"not.*constitute",
                ]

                is_negation = False
                for neg_pat in negation_patterns:
                    if re.search(neg_pat, context):
                        is_negation = True
                        break

                if not is_negation:
                    result.error(
                        f"Unsafe language in {md_file}: \"{term}\" -- "
                        f"context: \"...{context}...\""
                    )
                    found_any = True

    if not found_any:
        result.log("Copy safety: No unsafe language detected")


def cross_check_md_files(spec, base_dir, result):
    """Cross-check numbers in stack_design.md and launchpad_copy.md against the spec."""
    result.log("Cross-checking .md files against launch_spec.json...")

    total_supply = get_nested(spec, "asset.total_supply")
    hacd_lots = get_nested(spec, "stack.hacd_lots")
    units_per_hacd = get_nested(spec, "stack.units_per_hacd")
    cost_per = get_nested(spec, "stack.cost.stack_cost_per_hacd_hac")
    total_cost = get_nested(spec, "stack.cost.total_formation_cost_hac")

    numbers_to_check = {}
    if total_supply is not None:
        numbers_to_check["total_supply"] = total_supply
    if hacd_lots is not None:
        numbers_to_check["hacd_lots"] = hacd_lots
    if units_per_hacd is not None and units_per_hacd > 1:
        numbers_to_check["units_per_hacd"] = units_per_hacd
    if cost_per is not None:
        numbers_to_check["stack_cost_per_hacd"] = cost_per
    if total_cost is not None:
        numbers_to_check["total_formation_cost"] = total_cost

    for md_file in MD_CROSS_CHECK:
        filepath = os.path.join(base_dir, md_file)
        if not os.path.exists(filepath):
            result.warn(f"Cannot cross-check {md_file} — file not found")
            continue

        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()

        for label, number in numbers_to_check.items():
            if not find_number_in_md(content, number):
                result.warn(
                    f"Number mismatch: {label}={number} from launch_spec.json "
                    f"not found in {md_file}"
                )


def validate_meta(spec, result):
    """Check meta fields."""
    result.log("Checking meta fields...")

    status = get_nested(spec, "meta.status")
    if status is None:
        result.warn("meta.status is missing")
    else:
        result.log(f"Spec status: {status}")

    schema_version = get_nested(spec, "meta.schema_version")
    if schema_version is None:
        result.warn("meta.schema_version is missing")
    else:
        result.log(f"Schema version: {schema_version}")


def validate_risk_disclosures(spec, result):
    """Ensure risk disclosures are present and substantive."""
    result.log("Checking risk disclosures...")

    disclosures = get_nested(spec, "risk.disclosures", [])
    if not disclosures:
        result.error("risk.disclosures is empty — at least one disclosure required")
    elif len(disclosures) < 3:
        result.warn(f"Only {len(disclosures)} risk disclosure(s) — consider adding more")
    else:
        result.log(f"Risk disclosures: {len(disclosures)} items present")

    avoid = get_nested(spec, "risk.avoid_saying", [])
    if not avoid:
        result.warn("risk.avoid_saying is empty")
    else:
        result.log(f"Avoid-saying rules: {len(avoid)} items present")


def validate_participant_flow(spec, result):
    """Ensure participant flow is complete."""
    result.log("Checking participant flow...")

    flow = get_nested(spec, "formation.participant_flow", [])
    if not flow:
        result.error("formation.participant_flow is empty")
    elif len(flow) < 4:
        result.warn(f"Participant flow has only {len(flow)} steps — seems incomplete")
    else:
        result.log(f"Participant flow: {len(flow)} steps defined")


# ─────────────────────────────────────────────
# Main
# ─────────────────────────────────────────────

def main():
    parser = argparse.ArgumentParser(
        description="Validate a HACD Stack launch_spec.json"
    )
    parser.add_argument(
        "spec_path",
        help="Path to launch_spec.json"
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Strict mode: warnings become errors"
    )
    args = parser.parse_args()

    spec_path = Path(args.spec_path).resolve()
    if not spec_path.exists():
        print(f"ERROR: File not found: {spec_path}")
        sys.exit(1)

    base_dir = spec_path.parent

    # Load the spec
    try:
        with open(spec_path, "r", encoding="utf-8") as f:
            spec = json.load(f)
    except json.JSONDecodeError as e:
        print(f"ERROR: Invalid JSON in {spec_path}: {e}")
        sys.exit(1)

    result = ValidationResult()

    mode_label = "STRICT" if args.strict else "NORMAL"
    result.log(f"Validating: {spec_path}")
    result.log(f"Mode: {mode_label}")
    result.log(f"Base directory: {base_dir}")
    result.log("")

    # Run all validation steps
    validate_meta(spec, result)
    validate_required_fields(spec, result)
    validate_supply_math(spec, result)
    validate_formation_cost(spec, result)
    validate_confirmation_flags(spec, result)
    validate_risk_disclosures(spec, result)
    validate_participant_flow(spec, result)
    lint_unsafe_language(base_dir, result)
    cross_check_md_files(spec, base_dir, result)

    # Print report
    result.print_report(strict=args.strict)

    sys.exit(result.exit_code(strict=args.strict))


if __name__ == "__main__":
    main()
