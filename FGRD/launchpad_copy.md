# ForgeGuard on HACD

> Verified audit credentials, issued — not minted.

---

## Hero

### **The First PoW-Backed Verified Audit Credential**

Smart contract audits should be as hard to fake as the code they protect. ForgeGuard Audit Badges are **issued through HACD Stack** only after ForgeGuard completes a real security audit. Each badge contains the audited contract address, report hash, and ForgeGuard's verification signature — permanently anchored to a PoW-mined HACD container.

**ForgeGuard badges are verified credentials, not public tokens.**

---

## What is ForgeGuard?

ForgeGuard is an AI-powered security audit platform for smart contracts and dApps. When ForgeGuard completes a real security audit, the result is **issued** as a **Verified Audit Badge** through HACD Stack — a credential that contains the audited project name, contract address, report hash, and ForgeGuard's cryptographic verification.

This is not a public token launch. ForgeGuard controls badge issuance. Random users cannot stack ForgeGuard badges. Only projects that have completed a real ForgeGuard audit can receive a badge, and only ForgeGuard can initiate the Stack transaction.

Today, audit results live on centralized servers — PDFs, database entries, and badge images that anyone can copy or fabricate. ForgeGuard changes this by issuing each audit credential on a specific HACD unit, with the full audit payload embedded on-chain. The formation event is permanently recorded, creating a provenance trail that can be independently verified by anyone.

**One audit. One HACD. One verified badge. Permanently verifiable.**

---

## Why HACD?

Security credentials must be **unfakeable**, **traceable**, and **durable**. HACD provides all three by design.

| The Problem | How HACD Solves It |
|---|---|
| Audit badges can be forged for free | Each badge requires a PoW-mined HACD container + HAC formation cost |
| Credentials are stored on centralized databases | Badge formation is recorded permanently on-chain |
| No way to verify when or how a badge was created | Each badge traces back to a specific HACD unit and formation event |
| Badge images can be copied and displayed by anyone | The HACD container is unique and individually identifiable |
| Anyone can claim they've been audited | Badge payload contains contract address, report hash, and ForgeGuard's verification signature |

**Bitcoin proved PoW for money. HACD brings PoW to assets.**

ForgeGuard badges inherit the PoW difficulty of their HACD container. The formation cost — a real HACD unit plus a visible HAC payment — creates an economic trust signal that cannot be faked, duplicated, or inflated. The embedded payload makes the credential independently verifiable.

---

## Badge Payload

Every ForgeGuard badge contains a structured audit payload embedded in the HACD Stack. This is what makes the badge a verified credential — not just a token.

| Field | Description |
|---|---|
| **Audited Project** | Name of the project that completed the audit |
| **Contract Address** | On-chain address of the audited smart contract |
| **Chain** | Blockchain where the contract is deployed |
| **Report Hash** | SHA-256 hash of the full audit report — verifiable by anyone |
| **Audit Date** | When the audit was completed |
| **Audit Scope** | What was audited (e.g., full smart contract audit) |
| **ForgeGuard Verification** | ForgeGuard's cryptographic signature proving the audit is real |
| **HACD Name** | The PoW-mined container anchoring the credential |

> The report hash lets anyone verify the audit report's integrity. The ForgeGuard verification signature proves the badge was issued by ForgeGuard — not fabricated by a third party.

---

## How It Works

Earning a ForgeGuard Verified Audit Badge is a structured, verifiable process:

### Step-by-step

1. **Submit for audit** — Submit your smart contract to ForgeGuard's AI audit pipeline
2. **ForgeGuard completes audit** — ForgeGuard runs the security analysis and generates the audit report
3. **ForgeGuard verifies and signs** — ForgeGuard computes the report hash (SHA-256) and signs the result
4. **Assign your HACD** — The audited project provides a specific HACD name they own to anchor the badge
5. **Prepare resources** — The audited project ensures they have HACD + HAC for the stack cost and network fee
6. **ForgeGuard issues the badge** — ForgeGuard initiates the Stack transaction with the full audit payload
7. **Verify on-chain** — The badge is now permanently formed on the HACD, verifiable by anyone

### Formation cost reference

Each badge formation requires:
- **1 HACD** — the PoW-mined container for the badge
- **8 HAC stack cost** — the visible formation cost *(draft — pending issuer confirmation)*
- **Network fee** — standard Hacash transaction fee

> The formation cost is the on-chain cost of creating the credential. It does not represent a price floor or resale value. The cost is borne by the audited project as part of receiving a verified credential.

---

## Launch Details

| Parameter | Value |
|---|---|
| **Issuance model** | Verified credential issuance (not a public token launch) |
| **Asset type** | NFT — each badge is unique per audit |
| **Supply** | Demand-driven — one badge per completed audit, no fixed cap |
| **HACD per badge** | 1 badge per 1 HACD |
| **Stack cost** | 8 HAC per HACD *(draft — pending issuer confirmation)* |
| **Who can issue** | Only ForgeGuard (after completing a real audit) |
| **Badge payload** | Audited project, contract address, report hash, ForgeGuard verification |
| **Minimum HACD** | 1 HACD per credential |
| **Launch date** | *(Pending issuer confirmation)* |

### Launch phases *(draft — pending confirmation)*

| Phase | Description |
|---|---|
| **Phase 1: Retroactive Issuance** | Badges issued for the 12 projects already audited off-chain (projects must provide HACD names) |
| **Phase 2: Ongoing Credential Issuance** | Badges issued on an ongoing basis as ForgeGuard completes new audits |

---

## Utility

### At launch
- **Verifiable on-chain proof** that a smart contract completed the ForgeGuard AI security audit *(available once issuance is live)*
- **Embedded audit data** — contract address, report hash, and ForgeGuard verification in every badge
- **Traceable provenance** — each badge is tied to a specific HACD unit and a specific formation event
- **Independent verification** — anyone can verify the badge's payload on-chain without trusting ForgeGuard's servers
- **Public credential** — badge formation history is permanent and inspectable

### Future potential *(subject to development)*
- Re-audit and badge versioning capabilities
- Integration with DeFi protocols for automated trust scoring
- ForgeGuard verified registry for badge holders
- API for third-party verification of ForgeGuard badges

> Future features depend on continued development and should not be treated as commitments. See Risk Disclosure.

---

## FAQ

**Can anyone stack a ForgeGuard badge?**
No. ForgeGuard badges are verified credentials issued only after ForgeGuard completes a real security audit. Random HACD holders cannot self-form badges. Only ForgeGuard can initiate badge formation.

**Do I need HACD to get a ForgeGuard badge?**
Yes. Each badge is anchored to a specific HACD unit. The audited project must own at least 1 HACD to receive 1 badge.

**Do I need HAC?**
Yes. HAC is required for the stack cost (badge formation cost) and the standard Hacash network fee.

**What data is in the badge?**
Every badge contains: audited project name, contract address, blockchain, report hash (SHA-256), audit date, audit scope, ForgeGuard verification signature, and the HACD name.

**How can I verify a badge is real?**
Check the HACD on-chain. The badge payload includes ForgeGuard's verification signature and the report hash. You can independently verify both without trusting ForgeGuard's servers.

**Does a ForgeGuard badge mean my project is completely safe?**
No. The ForgeGuard AI audit pipeline is a tool that identifies known vulnerability patterns. No automated audit — or any audit — can certify the complete absence of security issues. A ForgeGuard badge verifies that the audit was completed, not that the code is flawless.

**What happens if I unstack my badge?**
*(Pending issuer confirmation — recommended behavior is that unstacking permanently destroys the badge to preserve credential integrity.)*

**Is this an investment product?**
No. ForgeGuard badges are functional security credentials. They are not investment products. No profit, return, or resale value is assured or promised.

**Can I sell or transfer my badge?**
The badge is tied to the HACD unit it was formed on. Transferring the HACD transfers the badge. *(Final transfer rules pending issuer confirmation.)*

---

## Risk Disclosure

> **Please read this section carefully before participating.**

- **AI audits are tools, not certifications of safety.** ForgeGuard's AI audit pipeline identifies known vulnerability patterns through automated analysis. No audit — automated or manual — can certify the complete absence of security flaws. A ForgeGuard badge verifies that an audit was completed, not that the code is free of all vulnerabilities.

- **Badge reflects audit at time of issuance.** If the audited project's code changes after badge issuance, the badge still reflects the original audit. Code changes are not automatically reflected in the badge payload.

- **Platform is in beta.** ForgeGuard is currently in beta. Features, audit scope, and badge properties may change as the platform develops.

- **Formation cost is not a price commitment.** The HAC stack cost and HACD required to form a badge represent the on-chain formation cost. This cost does not constitute a price floor, assured resale value, or return on investment.

- **HACD and HAC values fluctuate.** The market value of HACD units and HAC currency can change. Formation cost references are based on conditions at time of formation.

- **This is not financial advice.** Participating in ForgeGuard badge formation is not an investment. HACD Labs and ForgeGuard make no assurances about any financial outcome.

- **No listing assurance.** Launchpad participation does not assure listing, liquidity, or market access on any platform.

- **Human review required.** This Launchpad page contains draft parameters. Final formation rules and costs must be confirmed by the issuer and verified by HACD Labs before launch.

---

> *This is a draft Launchpad page for review. Final parameters must be confirmed by the issuer and HACD Labs before publication. This is not financial advice.*
