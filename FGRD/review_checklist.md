# Review Checklist: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Updated: 2026-06-24 (post-Roast Mode review)
> Status: Draft — all items require verification before Launchpad publication

---

## Formation Logic

- [x] Supply formula is internally consistent (`total_supply = hacd_lots × units_per_hacd` → 500 = 500 × 1)
- [ ] Total supply confirmed by issuer *(draft assumption: 500)*
- [ ] Supply model confirmed: fixed cap vs. uncapped/on-demand
- [ ] HACD lot count confirmed by issuer *(draft assumption: 500)*
- [ ] Units per HACD confirmed by issuer *(draft assumption: 1)*
- [ ] Stack cost per HACD confirmed by issuer *(draft assumption: 8 HAC)*
- [ ] Stack cost recipient specified (treasury / burn / lock / split)
- [x] Participant flow is documented (9-step process in stack_design.md, 8-step in launch_spec.json, 6-step summary in launchpad_copy.md)
- [ ] Formation gating logic confirmed (audit completion required before badge formation)
- [ ] Removal / unstacking behavior confirmed *(recommendation: burn on removal)*
- [ ] Network fee verified at current rates
- [ ] Badge tier structure confirmed (NFT vs. SFT)
- [x] Formation cost reference uses correct language ("on-chain formation cost," not "price floor")
- [x] Numbers in launch_spec.json match stack_design.md and launchpad_copy.md (validator confirmed)

---

## Copy Safety

- [x] No profit promise in any document
- [x] No misleading backing claim (formation cost described as "visible formation input," not "price floor")
- [x] No legal claims (all documents include "not financial advice" and "human review required")
- [x] No use of banned terms: "guaranteed," "floor price," "risk-free," "investment return," "moon," "yield," "profit" — verified across all 8 documents + launch_spec.json post-Roast Mode
- [x] No implication that HACD Labs endorses or certifies the project
- [x] No claim that ForgeGuard badges certify project safety
- [x] Risk disclosure is present and substantive (launchpad_copy.md, issuer_faq.md)
- [x] "Issuer confirmation required" is flagged on all assumption-based fields
- [x] "Final parameters must be verified by HACD Labs" disclaimer present on all documents
- [x] HACD terminology used correctly throughout:
  - [x] HACD described as "PoW-native asset container" (not "HAC + Diamond" or "just an NFT")
  - [x] Stack described as "forming/attaching an asset" (not "just minting")
  - [x] Stack cost described as "formation cost" (not "price floor" or "price commitment")
  - [x] Formation language used consistently (not "minting" or "deploying")
- [x] Utility language uses temporal qualifiers for unlaunched features ("at launch," "available once formation is live")

---

## Launch Readiness

- [ ] Ticker confirmed by issuer *(draft: FGRD — note: FGRD has historical collision with Figure Technologies, consider FORG/FGBD/GUARD)*
- [ ] X / community links provided *(BLOCKER — zero community presence)*
- [ ] Launch date target specified
- [ ] Launch method confirmed (open vs. gated by audit completion)
- [ ] Launch phases confirmed (retroactive formation for 12 existing audits, then public)
- [ ] Minimum HACD per participant confirmed *(draft: 1)*
- [ ] Maximum HACD per participant confirmed
- [ ] Designated address requirement confirmed (draft: none)
- [ ] Utility at launch confirmed
- [ ] Future utility outlined (no overpromising)
- [ ] "Do not promise" list confirmed by issuer
- [ ] Legal / regulatory sensitivities reviewed
- [x] Issuer contact information present (Telegram + email)
- [ ] Issuer signature on intake form obtained
- [ ] HACD Labs final review completed

---

## Document Completeness

| # | Document | Created | Roast Reviewed | Clean |
|---|---|---|---|---|
| 1 | `incubator_fit_review.md` | ✅ | ✅ | ✅ |
| 2 | `project_profile.md` | ✅ | ✅ | ✅ |
| 3 | `stack_design.md` | ✅ | ✅ | ✅ (fixed) |
| 4 | `launch_spec.json` | ✅ | ✅ | ✅ (fixed) |
| 5 | `launchpad_copy.md` | ✅ | ✅ | ✅ (fixed) |
| 6 | `issuer_faq.md` | ✅ | ✅ | ✅ (fixed) |
| 7 | `x_announcement.md` | ✅ | ✅ | ✅ |
| 8 | `review_checklist.md` | ✅ | ✅ | ✅ (updated) |

### Supporting files

| File | Created | Purpose |
|---|---|---|
| `issuer_intake_form.md` | ✅ | Structured intake from Google Form answers |
| `sample_google_form_answers.md` | ✅ | Raw builder submission |
| `research_report.md` | ✅ | Live market snapshot, name/ticker check, Launchpad scan |
| `prompts/google_form_to_intake.md` | ✅ | Mapper prompt for future builder submissions |
| `prompts/web_search.md` | ✅ | Research Mode prompt |
| `prompts/roast_mode.md` | ✅ | Brutal pre-submission review prompt |
| `scripts/validate_launch_spec.py` | ✅ | Automated spec + copy validator |

---

## Summary

| Category | Passed | Pending | Total |
|---|---|---|---|
| **Formation logic** | 4 | 10 | 14 |
| **Copy safety** | 12 | 0 | 12 |
| **Launch readiness** | 1 | 14 | 15 |
| **Overall** | **17** | **24** | **41** |

**Status: 17/41 checks passed.** Copy safety is 12/12 clean after Roast Mode fixes. The 24 pending items are all dependent on issuer confirmation of draft assumptions. No blockers in AI-controllable categories remain.

---


> *This is a draft review checklist. All pending items require issuer confirmation before the package can be submitted to HACD Labs for final review. This is not financial advice.*

