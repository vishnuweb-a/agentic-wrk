# Stack Design: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Updated: 2026-06-28 (post-reviewer feedback — credential issuance model)
> Status: Draft — contains assumptions that require issuer confirmation

---

## Issuance Model

**Verified Credential Issuance**

ForgeGuard uses HACD Stack to issue **Verified Audit Badges** — not as a public token launch, but as a **credentialed issuance model**. Badges are created only after ForgeGuard completes a real security audit. Random users cannot stack ForgeGuard badges. Only ForgeGuard (the auditor) can initiate badge formation after verifying a completed audit.

The audited project assigns the audit result to a specific HACD name they own, and ForgeGuard issues the badge through HACD Stack with the full audit payload embedded.

> This is **not** a public token launch. It is a verified credential issuance where ForgeGuard controls badge creation.

---

## Asset Type

**NFT (unique credential per audit)**

Each ForgeGuard badge is a unique on-chain credential tied to a specific audit event, a specific smart contract, and a specific HACD unit. No two badges share the same audit payload — each one represents a distinct, verified audit.

> NFT is the correct structure because every audit is unique: different project, different contract address, different report, different date. Badge tiers are not needed — the payload itself differentiates each credential.

---

## Supply

| Parameter | Value | Status |
|---|---|---|
| **Supply model** | Demand-driven (one badge per completed audit) | ✅ *Confirmed by reviewer feedback* |
| **Total supply** | Uncapped — grows with each completed audit | ✅ *Confirmed* |
| **Units per HACD** | 1 badge per 1 HACD | ✅ |

### Supply rationale

Supply is demand-driven because:
- Each badge represents a real, completed audit — artificial scarcity would limit how many projects can receive verified credentials
- Badge legitimacy comes from the audit payload (contract address, report hash, ForgeGuard verification), not from scarcity
- Scarcity would force ForgeGuard to choose which projects can receive on-chain credentials, which undermines the platform's purpose
- If demand grows, supply grows — this is appropriate for a credential, not a speculative asset

### Supply formula

```
total_supply = total_completed_audits × 1 badge per audit
```

> There is no fixed cap. Each completed ForgeGuard audit can result in one badge formation on one HACD.

---

## Stack Payload

Each ForgeGuard badge contains a structured audit payload embedded in the HACD Stack. This payload is the core of the verified credential — it makes the badge independently verifiable.

### Payload schema

```json
{
  "audited_project": "ProjectName",
  "contract_address": "0x1234...abcd",
  "chain": "Ethereum",
  "report_hash": "sha256:a1b2c3d4e5f6...",
  "audit_date": "2026-06-24T00:00:00Z",
  "audit_scope": "Full smart contract audit",
  "forgeguard_verification": "fg_sig_v1:...",
  "hacd_name": "ABEKYS"
}
```

| Field | Description | Required |
|---|---|---|
| `audited_project` | Name of the project that was audited | ✅ |
| `contract_address` | On-chain address of the audited smart contract | ✅ |
| `chain` | Blockchain where the audited contract is deployed | ✅ |
| `report_hash` | SHA-256 hash of the full audit report | ✅ |
| `audit_date` | ISO 8601 timestamp of audit completion | ✅ |
| `audit_scope` | Description of what was audited | ✅ |
| `forgeguard_verification` | ForgeGuard's cryptographic signature verifying the audit | ✅ |
| `hacd_name` | The HACD unit the badge is formed on | ✅ |

> The `report_hash` allows anyone to verify the audit report's integrity. The `forgeguard_verification` signature proves ForgeGuard authorized the badge. Together, these make the credential independently verifiable without trusting ForgeGuard's servers.

---

## Stack Cost

| Parameter | Value | Status |
|---|---|---|
| **Cost per HACD** | 8 HAC | ⚠️ *Draft assumption — Needs issuer confirmation* |
| **Cost bearer** | Audited project (as part of audit service) | ⚠️ *Needs issuer confirmation* |
| **Network fee** | Standard Hacash network fee | ⚠️ *Verify at time of launch* |

### Stack cost rationale (draft)

A stack cost of 8 HAC per HACD is assumed based on:
- The badge is a professional-grade security credential — the cost should reflect seriousness without being prohibitive
- 8 HAC creates a meaningful formation cost that signals commitment
- The cost is borne by the audited project as part of receiving a verified credential, not by speculators

> ⚠️ Do not describe this as a price floor or resale commitment. Use: **"on-chain formation cost"** or **"visible formation input."** ForgeGuard does not have a redemption mechanism that assures badge value at formation cost.

### Stack cost recipient

*Needs issuer confirmation — builder should specify:*
- [ ] HAC goes to ForgeGuard treasury (for platform development)
- [ ] HAC is burned (deflationary signal)
- [ ] HAC is locked (time-locked or permanent)
- [ ] HAC is split (e.g., 50% treasury, 50% burned)

---

## Formation Rules

### Issuance structure

| Rule | Value |
|---|---|
| 1 HACD = 1 badge (1 audit credential) | ✅ |
| ForgeGuard controls badge issuance | ✅ |
| Random users **cannot** self-form badges | ✅ |
| Badge is only created after a real, completed audit | ✅ |
| Badge payload must include contract address + report hash | ✅ |
| Each badge pays 8 HAC stack cost | ⚠️ *Draft assumption* |

### Formation prerequisites

Badge formation requires **all** of the following:

1. **Completed audit**: The project must have completed the ForgeGuard AI audit pipeline
2. **ForgeGuard verification**: ForgeGuard must verify and sign the audit result
3. **HACD assignment**: The audited project must designate a specific HACD name they own to receive the badge
4. **ForgeGuard initiation**: Only ForgeGuard can trigger the Stack transaction — the audited project cannot self-form

> Badge formation is **not open** to arbitrary HACD holders. This is an issuer-controlled credential, not a public Stack launch.

---

## Participant Flow

```
1. Project submits smart contract to ForgeGuard AI audit pipeline
2. ForgeGuard completes the security audit
3. ForgeGuard generates audit report and computes report hash (SHA-256)
4. ForgeGuard signs the audit result (forgeguard_verification)
5. Audited project provides their HACD name to ForgeGuard
6. Audited project prepares HACD + HAC for stack cost + network fee
7. ForgeGuard constructs the badge payload (project, contract, hash, signature)
8. ForgeGuard initiates the Stack transaction — badge formation begins
9. Badge is formed on the designated HACD with full audit payload
10. Anyone can verify the badge by checking the HACD and payload on-chain
```

### Visual flow

```
[Project Submits Code] → [ForgeGuard Audits] → [Report Generated]
        ↓
[ForgeGuard Signs Result] → [Project Assigns HACD Name]
        ↓
[ForgeGuard Issues Badge via Stack TX] → [Badge Formed on HACD with Payload]
        ↓
[Anyone Can Verify: contract address + report hash + ForgeGuard signature]
```

---

## Removal / Burn Logic

*Needs issuer confirmation — the builder must decide what happens when a badge is unstacked from its HACD.*

### Recommended options:

| Option | Behavior | Recommended For |
|---|---|---|
| **Burn on removal** | Unstacking permanently destroys the badge. The HACD is freed but the credential is gone. | Strongest credential integrity — a badge is forever tied to its HACD or destroyed. |
| **Disable on removal** | Unstacking deactivates the badge. It no longer displays as "verified" but the formation record persists. | Moderate — allows HACD reuse while preserving audit history. |
| **Transfer on removal** | Unstacking detaches the badge, which can be re-stacked on a different HACD. | Weakest — allows credential to float, which undermines the 1:1 provenance model. |

**Recommendation:** **Burn on removal.** For a verified audit credential, the badge should be permanently tied to its HACD container. If unstacked, the credential is destroyed. This preserves the integrity of the 1:1 provenance model and prevents badge laundering (re-stacking a badge earned by one project onto HACD owned by another project).

---

> *This is a draft Stack design. All assumptions marked with ⚠️ require issuer confirmation. Final parameters must be verified by HACD Labs before Launchpad publication. This is not financial advice.*
