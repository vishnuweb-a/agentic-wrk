# Stack Design: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Status: Draft — contains assumptions that require issuer confirmation

---

## Asset Type

**NFT-like credential (SFT recommended)**

Each ForgeGuard badge is a unique security credential tied to a specific audit event and a specific HACD unit. However, badges may benefit from a **Semi-Fungible Token (SFT)** structure if the builder introduces badge tiers (e.g., Basic Scan, Full Audit, Critical Review). Under SFT, badges within the same tier share properties but remain individually identifiable by their HACD container.

> *Needs issuer confirmation — builder should confirm NFT (all badges unique) vs. SFT (badges grouped by tier but individually anchored to HACD).*

---

## Supply

| Parameter | Value | Status |
|---|---|---|
| **Total supply** | 500 badges | ⚠️ *Draft assumption — Needs issuer confirmation* |
| **HACD lots** | 500 | ⚠️ *Draft assumption — 1:1 with total supply* |
| **Units per HACD** | 1 badge per 1 HACD | ⚠️ *Draft assumption* |

### Supply rationale (draft)

A fixed supply of 500 badges is assumed based on:
- The credential model benefits from scarcity — only 500 projects can hold a ForgeGuard badge at any time
- This creates urgency for early badge formation while keeping supply manageable for a beta-stage product
- If demand exceeds 500, the builder can propose a supply expansion through a new Stack round

**Alternative: Uncapped / on-demand supply.** If the builder prefers badges to be formed whenever an audit is completed (no cap), supply becomes demand-driven. This removes scarcity but improves accessibility. The builder must decide.

### Supply formula

```
total_supply = total_hacd_lots × units_per_hacd_lot
500 badges  = 500 HACD       × 1 badge per HACD
```

---

## Stack Cost

| Parameter | Value | Status |
|---|---|---|
| **Cost per HACD** | 8 HAC | ⚠️ *Draft assumption — Needs issuer confirmation* |
| **Estimated total formation cost** | 4,000 HAC (500 lots × 8 HAC) | ⚠️ *Derived from assumptions* |
| **Network fee** | Standard Hacash network fee | ⚠️ *Verify at time of launch* |

### Stack cost rationale (draft)

A stack cost of 8 HAC per HACD is assumed based on:
- The badge is a professional-grade security credential, not a meme or collectible — the cost should reflect seriousness without being prohibitive
- 8 HAC creates a meaningful formation cost that signals commitment
- The cost is accessible enough for small development teams while expensive enough to deter frivolous formation

### Formation cost reference

```
formation_cost_hac      = total_hacd_lots × stack_cost_per_hacd
                        = 500 × 8 HAC = 4,000 HAC

minimum_formation_ref   = 1 HACD + 8 HAC + network fee
```

> ⚠️ Do not describe this as a price floor or resale commitment. Use: **"on-chain formation cost"** or **"visible formation input."** ForgeGuard does not have a redemption mechanism that assures badge value at formation cost.

### Stack cost recipient

*Needs issuer confirmation — builder should specify:*
- [ ] HAC goes to ForgeGuard treasury (for platform development)
- [ ] HAC is burned (deflationary signal)
- [ ] HAC is locked (time-locked or permanent)
- [ ] HAC is split (e.g., 50% treasury, 50% burned)

---

## Formation Rules

### Default structure (draft)

| Rule | Value |
|---|---|
| 1 HACD = 1 Stack lot | ✅ |
| Each Stack lot forms 1 ForgeGuard badge | ✅ |
| Each Stack lot pays 8 HAC | ⚠️ *Draft assumption* |
| All lots have the same rules | ⚠️ *Needs confirmation — may change if badge tiers are introduced* |

### Formation prerequisites

A project must complete the ForgeGuard AI audit pipeline before badge formation is available. Badge formation is not open to arbitrary participants — only projects that have passed the audit can form a badge.

> *Needs issuer confirmation — builder should confirm whether badge formation is gated by audit completion or open to all HACD holders.*

### Tiered formation (optional — needs confirmation)

If the builder introduces badge tiers, formation rules may differ by tier:

| Tier | Stack Cost (HAC) | Audit Scope | Badge Properties |
|---|---|---|---|
| Basic Scan | 4 HAC | Automated vulnerability scan | Standard badge |
| Full Audit | 8 HAC | Comprehensive AI analysis | Enhanced badge |
| Critical Review | 16 HAC | Full audit + manual review | Premium badge |

> *This tiered model is a suggestion only. The builder must confirm whether tiers are desired.*

---

## Participant Flow

```
1. Complete ForgeGuard AI audit pipeline for your project
2. Receive audit completion confirmation from ForgeGuard
3. Acquire 1 HACD unit (if not already held)
4. Prepare enough HAC for stack cost (8 HAC draft) + network fee
5. Navigate to ForgeGuard Launchpad page
6. Enter HACD name (e.g., ABEKYS)
7. Confirm Stack transaction — badge formation begins
8. Verify formed ForgeGuard badge on Launchpad / explorer
9. Display badge as verifiable proof of completed audit
```

### Visual flow

```
[Audit Complete] → [Acquire HACD] → [Prepare HAC] → [Enter HACD Name]
        ↓
[Confirm Stack TX] → [Badge Formed on HACD] → [Verify on Explorer]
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

**Recommendation:** **Burn on removal.** For a security credential, the badge should be permanently tied to its HACD container. If unstacked, the credential is destroyed. This preserves the integrity of the 1:1 provenance model and prevents badge laundering (re-stacking a badge earned by one project onto HACD owned by another project).

---

> *This is a draft Stack design. All assumptions marked with ⚠️ require issuer confirmation. Final parameters must be verified by HACD Labs before Launchpad publication. This is not financial advice.*
