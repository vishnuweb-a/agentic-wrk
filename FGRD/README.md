# FGRD — ForgeGuard HACD Stack Launch Package

> **HACD Labs Incubator — Cohort 2 Submission**
> **Project:** ForgeGuard
> **Ticker:** FGRD (draft — pending issuer confirmation)
> **Category:** AI / Utility / Security / Credential
> **Submitted:** 2026-06-24
> **Updated:** 2026-06-28 (post-reviewer feedback — credential issuance model)
> **Status:** Draft — requires issuer confirmation on 13 fields

---

## What is ForgeGuard?

AI-powered verified audit badges issued through HACD Stack after ForgeGuard completes a real security audit. Each badge contains the audited project name, contract address, report hash, and ForgeGuard's verification signature — permanently anchored to a PoW-mined HACD container.

**This is not a public token launch.** ForgeGuard controls badge issuance. Badges are verified credentials created only after a real audit.

**Bitcoin proved PoW for money. HACD brings PoW to assets. ForgeGuard brings PoW to verified audit credentials.**

---

## Package Contents

### 8-Document Launch Package

| # | Document | Description |
|---|---|---|
| 1 | [`incubator_fit_review.md`](./incubator_fit_review.md) | Project fit assessment — **Strong fit** |
| 2 | [`project_profile.md`](./project_profile.md) | One-pager: problem, concept, target users, readiness |
| 3 | [`stack_design.md`](./stack_design.md) | Issuance model, payload schema, formation rules |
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
| **Issuance model** | Verified credential issuance | ✅ Confirmed (reviewer feedback) |
| **Supply model** | Demand-driven (one badge per audit) | ✅ Confirmed (reviewer feedback) |
| **Asset type** | NFT (each badge unique per audit) | ✅ Confirmed (reviewer feedback) |
| **HACD per badge** | 1 badge per 1 HACD | ✅ Confirmed |
| **Stack cost** | 8 HAC per HACD | Draft assumption |
| **Badge payload** | Project, contract address, report hash, ForgeGuard signature | ✅ Defined |
| **Who can issue** | Only ForgeGuard (after real audit) | ✅ Confirmed (reviewer feedback) |

---

## Validation

Run the validator:

```bash
python scripts/validate_launch_spec.py launch_spec.json          # Normal mode
python scripts/validate_launch_spec.py launch_spec.json --strict  # Strict mode
```

> **Note:** The validator may need updates to accommodate the new credential issuance model and payload schema. Verify that the validator handles `null` total_supply (demand-driven) and the new `payload_schema` field.

---

## Review Status

- ✅ **Reviewer feedback applied** — credential issuance model adopted (not public token launch)
- ✅ **Issuance model: 6/6 resolved** — model, supply, asset type, formation gating all confirmed
- ✅ **Copy safety: 16/16 clean** — zero banned terms, no public launch language
- ✅ **Badge payload: 8/8 fields defined** — pending engineering implementation
- ⏳ **13 fields awaiting issuer confirmation** (down from 22)
- ⏳ **2 engineering items pending** (payload implementation, verification signature infra)
- ⏳ **HACD Labs review pending**

---

## Contact

- **Founder:** Arjun Mehta
- **Telegram:** @arjun_forgeguard
- **Email:** arjun@forgeguard.io
- **Website:** https://forgeguard.io

---

> *This is a draft issuance package for review. Final parameters must be confirmed by the issuer and HACD Labs before Launchpad publication. This is not financial advice.*
