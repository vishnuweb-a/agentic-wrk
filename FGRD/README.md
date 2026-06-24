# FGRD — ForgeGuard HACD Stack Launch Package

> **HACD Labs Incubator — Cohort 2 Submission**
> **Project:** ForgeGuard
> **Ticker:** FGRD (draft — pending issuer confirmation)
> **Category:** AI / Utility / Security
> **Submitted:** 2026-06-24
> **Status:** Draft — requires issuer confirmation on 22 fields

---

## What is ForgeGuard?

AI-powered threat detection badges formed on HACD that verify security audit completion for smart contracts and dApps. Each badge is a PoW-backed security credential — formed, not minted — anchored to a specific HACD unit with a visible HAC formation cost.

**Bitcoin proved PoW for money. HACD brings PoW to assets. ForgeGuard brings PoW to security credentials.**

---

## Package Contents

### 8-Document Launch Package

| # | Document | Description |
|---|---|---|
| 1 | [`incubator_fit_review.md`](./incubator_fit_review.md) | Project fit assessment — **Strong fit** |
| 2 | [`project_profile.md`](./project_profile.md) | One-pager: problem, concept, target users, readiness |
| 3 | [`stack_design.md`](./stack_design.md) | Asset type, supply math, Stack cost, formation rules |
| 4 | [`launch_spec.json`](./launch_spec.json) | Machine-readable specification (validator-checked) |
| 5 | [`launchpad_copy.md`](./launchpad_copy.md) | Public-facing Launchpad page copy |
| 6 | [`issuer_faq.md`](./issuer_faq.md) | FAQ for issuers and participants |
| 7 | [`x_announcement.md`](./x_announcement.md) | X/Twitter announcement drafts |
| 8 | [`review_checklist.md`](./review_checklist.md) | Formation logic, copy safety, launch readiness checks |

### Supporting Files

| File | Description |
|---|---|
| [`issuer_intake_form.md`](./issuer_intake_form.md) | Structured intake from Google Form answers |
| [`research_report.md`](./research_report.md) | Live market snapshot, name/ticker availability, Launchpad scan |
| [`sample_google_form_answers.md`](./sample_google_form_answers.md) | Raw builder submission |
| [`skill.md`](./skill.md) | HACD Issuance Skill instructions |

### Prompts & Tools

| File | Description |
|---|---|
| [`prompts/google_form_to_intake.md`](./prompts/google_form_to_intake.md) | Google Form → Intake Form mapper prompt |
| [`prompts/web_search.md`](./prompts/web_search.md) | Research Mode prompt for live data |
| [`prompts/roast_mode.md`](./prompts/roast_mode.md) | Pre-submission brutal review prompt |
| [`scripts/validate_launch_spec.py`](./scripts/validate_launch_spec.py) | Automated spec + copy validator |

---

## Quick Stats

| Parameter | Value | Status |
|---|---|---|
| **Total supply** | 500 badges | Draft assumption |
| **HACD lots** | 500 (1:1) | Draft assumption |
| **Stack cost** | 8 HAC per HACD | Draft assumption |
| **Total formation cost** | 4,000 HAC | Draft assumption |
| **Asset type** | SFT (recommended) | Draft assumption |
| **Formation gating** | Audit completion required | Draft assumption |

---

## Validation

Run the validator:

```bash
python scripts/validate_launch_spec.py launch_spec.json          # Normal mode
python scripts/validate_launch_spec.py launch_spec.json --strict  # Strict mode
```

**Normal mode result:** `[OK] launch spec passed basic validation`
- All 14 required fields present
- Supply formula: 500 = 500 × 1 ✅
- Formation cost: 4000 HAC = 500 × 8 HAC ✅
- Copy safety: No unsafe language detected ✅
- Cross-check: Numbers match across all .md files ✅

**Strict mode:** 3 expected errors (issuer_confirmed, hacd_labs_reviewed, 22 fields needing confirmation)

---

## Review Status

- ✅ **Roast Mode review completed** — 15 issues found and fixed
- ✅ **Copy safety: 12/12 clean** — zero banned terms across all documents
- ✅ **Supply math verified** — validator confirms consistency
- ⏳ **22 fields awaiting issuer confirmation**
- ⏳ **HACD Labs review pending**

---

## Contact

- **Founder:** Arjun Mehta
- **Telegram:** @arjun_forgeguard
- **Email:** arjun@forgeguard.io
- **Website:** https://forgeguard.io

---

> *This is a draft issuance package for review. Final parameters must be confirmed by the issuer and HACD Labs before Launchpad publication. This is not financial advice.*
