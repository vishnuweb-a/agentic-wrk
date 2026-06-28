# Review Checklist: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Updated: 2026-06-28 (post-reviewer feedback — credential issuance model)
> Status: Draft — all items require verification before Launchpad publication

---

## Issuance Model

- [x] Issuance model defined: verified credential issuance (not public token launch)
- [x] ForgeGuard controls badge issuance — random users cannot self-form
- [x] Supply model confirmed: demand-driven (one badge per completed audit, no fixed cap)
- [x] Asset type confirmed: NFT (each badge unique per audit payload)
- [x] Badge payload schema defined (audited project, contract address, report hash, ForgeGuard verification)
- [x] Formation gating confirmed: ForgeGuard-initiated only, after real audit completion

---

## Formation Logic

- [x] Units per HACD: 1 badge per 1 HACD
- [ ] Stack cost per HACD confirmed by issuer *(draft assumption: 8 HAC)*
- [ ] Cost bearer confirmed: audited project or ForgeGuard treasury
- [ ] Stack cost recipient specified (treasury / burn / lock / split)
- [x] Participant flow is documented (10-step process in stack_design.md, matching launch_spec.json and launchpad_copy.md)
- [ ] Removal / unstacking behavior confirmed *(recommendation: burn on removal)*
- [ ] Network fee verified at current rates
- [x] Formation cost reference uses correct language ("on-chain formation cost," not "price floor")
- [x] Numbers in launch_spec.json match stack_design.md and launchpad_copy.md

---

## Badge Payload

- [x] Payload schema includes `audited_project` field
- [x] Payload schema includes `contract_address` field
- [x] Payload schema includes `chain` field
- [x] Payload schema includes `report_hash` field (SHA-256)
- [x] Payload schema includes `audit_date` field (ISO 8601)
- [x] Payload schema includes `audit_scope` field
- [x] Payload schema includes `forgeguard_verification` field (cryptographic signature)
- [x] Payload schema includes `hacd_name` field
- [ ] Payload schema implementation built *(engineering work pending)*
- [ ] ForgeGuard verification signature infrastructure built *(engineering work pending)*

---

## Copy Safety

- [x] No profit promise in any document
- [x] No misleading backing claim (formation cost described as "visible formation input," not "price floor")
- [x] No legal claims (all documents include "not financial advice" and "human review required")
- [x] No use of banned terms: "guaranteed," "floor price," "risk-free," "investment return," "moon," "yield," "profit" — verified across all documents
- [x] No implication that HACD Labs endorses or certifies the project
- [x] No claim that ForgeGuard badges certify project safety
- [x] No language implying random users can stack or form badges
- [x] Risk disclosure is present and substantive (launchpad_copy.md, issuer_faq.md)
- [x] "Issuer confirmation required" is flagged on all assumption-based fields
- [x] "Final parameters must be verified by HACD Labs" disclaimer present on all documents
- [x] HACD terminology used correctly throughout:
  - [x] HACD described as "PoW-native asset container" (not "HAC + Diamond" or "just an NFT")
  - [x] Stack described as "forming/issuing an asset" (not "just minting")
  - [x] Stack cost described as "formation cost" (not "price floor" or "price commitment")
  - [x] Formation language used consistently (not "minting" or "deploying")
  - [x] Issuance language used: "issued," "verified credential," not "public token launch"
- [x] Utility language uses temporal qualifiers for unlaunched features ("at launch," "available once issuance is live")

---

## Launch Readiness

- [ ] Ticker confirmed by issuer *(draft: FGRD — note: FGRD has historical collision with Figure Technologies, consider FORG/FGBD/GUARD)*
- [ ] X / community links provided *(BLOCKER — zero community presence)*
- [ ] Launch date target specified
- [x] Launch method confirmed: issuer-gated credential issuance *(confirmed by reviewer feedback)*
- [ ] Launch phases confirmed (retroactive issuance for 12 existing audits, then ongoing)
- [x] Minimum HACD per participant: 1
- [ ] Maximum badges per project confirmed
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

| # | Document | Created | Updated (Credential Model) | Clean |
|---|---|---|---|---|
| 1 | `incubator_fit_review.md` | ✅ | ✅ | ✅ |
| 2 | `project_profile.md` | ✅ | ✅ | ✅ |
| 3 | `stack_design.md` | ✅ | ✅ | ✅ |
| 4 | `launch_spec.json` | ✅ | ✅ | ✅ |
| 5 | `launchpad_copy.md` | ✅ | ✅ | ✅ |
| 6 | `issuer_faq.md` | ✅ | ✅ | ✅ |
| 7 | `x_announcement.md` | ✅ | ✅ | ✅ |
| 8 | `review_checklist.md` | ✅ | ✅ | ✅ |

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
| **Issuance model** | 6 | 0 | 6 |
| **Formation logic** | 5 | 4 | 9 |
| **Badge payload** | 8 | 2 | 10 |
| **Copy safety** | 16 | 0 | 16 |
| **Launch readiness** | 3 | 11 | 14 |
| **Overall** | **38** | **17** | **55** |

**Status: 38/55 checks passed.** Issuance model is fully resolved (6/6). Copy safety is 16/16 clean. Badge payload schema is defined (8/8 fields), pending engineering implementation (2 items). The 17 pending items are dependent on issuer confirmation of remaining parameters and engineering build-out. Reviewer feedback has resolved the critical design questions (issuance model, supply model, asset type).

---


> *This is a draft review checklist. All pending items require issuer confirmation or engineering implementation before the package can be submitted to HACD Labs for final review. This is not financial advice.*

