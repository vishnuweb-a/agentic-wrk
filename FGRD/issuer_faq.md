# FAQ: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Updated: 2026-06-28 (post-reviewer feedback — credential issuance model)
> Status: Draft — requires issuer confirmation

---

## General

### What is ForgeGuard?
ForgeGuard is an AI-powered security audit platform for smart contracts. When ForgeGuard completes a real security audit, the result is **issued** as a verified audit badge through HACD Stack — a credential containing the audited project name, contract address, report hash, and ForgeGuard's verification signature, permanently anchored to a specific HACD unit.

### What is a ForgeGuard badge?
A ForgeGuard badge is a PoW-backed verified audit credential. It proves that a specific smart contract has completed the ForgeGuard AI audit pipeline. Each badge is issued by ForgeGuard on a unique HACD unit with a visible HAC formation cost and contains the full audit payload — including the contract address and report hash — creating a permanent, verifiable on-chain record.

### How is this different from other audit badges?
Most audit badges are images or tokens minted at near-zero cost on centralized or low-cost chains. They can be copied, faked, or removed by the hosting provider, and they contain no verifiable audit data. ForgeGuard badges are **verified credentials issued through HACD Stack** — each one requires a PoW-mined HACD container, a HAC formation cost, and contains the audited contract address, report hash, and ForgeGuard's cryptographic verification. The badge is independently verifiable without trusting ForgeGuard's servers.

### Is this a public token launch?
**No.** ForgeGuard does not operate as a public token launch where anyone can stack. Badges are **verified credentials** issued only after ForgeGuard completes a real security audit. ForgeGuard controls badge issuance — random HACD holders cannot self-form badges.

---

## HACD & HAC

### Do I need HACD?
Yes. Each ForgeGuard badge is anchored to a specific HACD unit. The audited project needs at least **1 HACD** to receive **1 badge**. The HACD serves as the permanent container for the audit credential.

### Do I need HAC?
Yes. HAC is needed for two things:
1. **Stack cost** — the formation cost to create the badge (amount pending issuer confirmation)
2. **Network fee** — the standard Hacash transaction fee

### Where can I get HACD and HAC?
HACD and HAC can be obtained through supported exchanges and the Hacash network. Check [hacash.org](https://hacash.org) for current options. *(Verify current availability before transacting.)*

### What is the stack cost?
The stack cost is the amount of HAC paid during badge formation. It represents the visible, on-chain cost of creating the credential. The cost is borne by the audited project as part of receiving a verified audit badge. *(Exact amount pending issuer confirmation.)*

### Does the stack cost set a price floor for the badge?
**No.** The stack cost is the on-chain formation cost — the amount of HAC consumed to create the badge. It does not set a price floor, determine resale value, or assure any market price. The market value of a badge, HACD, or HAC can change independently.

---

## Audit Process

### How does the ForgeGuard audit work?
ForgeGuard uses an AI-driven pipeline to scan smart contract code for known vulnerability patterns. The audit is automated and produces a structured result. ForgeGuard then generates a report hash (SHA-256) and signs the result with a verification signature before issuing the badge through HACD Stack.

### Does a ForgeGuard badge mean my project is completely safe?
**No.** The ForgeGuard AI audit pipeline identifies known vulnerability patterns through automated analysis. No audit — automated or manual — can guarantee the complete absence of security issues. A ForgeGuard badge verifies that the audit process was completed, not that the code is flawless.

### Can anyone stack a ForgeGuard badge?
**No.** Badge issuance is controlled by ForgeGuard. Only projects that have completed a real ForgeGuard audit can receive a badge, and only ForgeGuard can initiate the Stack transaction. Random HACD holders cannot self-form ForgeGuard badges.

### What data is embedded in each badge?
Every badge contains: audited project name, contract address, blockchain, report hash (SHA-256), audit date, audit scope, ForgeGuard verification signature, and the HACD name it's anchored to. This data is embedded in the HACD Stack payload and can be independently verified on-chain.

### Can I verify a badge without trusting ForgeGuard's servers?
Yes. The badge payload is embedded on-chain in the HACD Stack. You can check the report hash against the audit report, and verify ForgeGuard's cryptographic signature, without relying on ForgeGuard's centralized infrastructure.

### What if my code changes after I receive a badge?
The badge reflects the audit at the time of issuance. If your code changes after receiving a badge, the badge still references the original contract address and report hash. *(The builder should specify whether re-auditing and badge versioning is supported.)*

---

## Badge Issuance

### How do I earn a ForgeGuard badge?
1. Submit your smart contract to the ForgeGuard AI audit pipeline
2. ForgeGuard completes the security audit and generates the report
3. ForgeGuard computes the report hash (SHA-256) and signs the result
4. You provide a specific HACD name you own to anchor the badge
5. You prepare HACD + HAC for the stack cost + network fee
6. ForgeGuard initiates the Stack transaction with the full audit payload
7. Your badge is formed on your HACD — verifiable by anyone on-chain

### Can I form a badge myself?
**No.** Badge formation can only be initiated by ForgeGuard after verifying a completed audit. Even if you own HACD and HAC, you cannot self-form a ForgeGuard badge. This ensures every badge represents a genuine, ForgeGuard-verified audit.

### Can I earn multiple badges?
*(Pending issuer confirmation — the builder should specify whether a single project can earn multiple badges, e.g., one per audit version or one per contract.)*

### What happens if I unstack my badge?
*(Pending issuer confirmation — recommended behavior is permanent badge destruction on unstacking to preserve credential integrity.)*

### Can I transfer my badge?
The badge is tied to the HACD unit it was formed on. Transferring the HACD transfers the badge with it. *(Final transfer rules pending issuer confirmation.)*

---

## Investment & Legal

### Is this an investment product?
**No.** ForgeGuard badges are functional security credentials. They are not investment products, securities, or financial instruments. No profit, return, yield, or resale value is assured or promised.

### Is participation in badge formation financial advice?
**No.** Neither HACD Labs nor ForgeGuard provides financial advice. Receiving a ForgeGuard badge is an on-chain action to anchor a verified audit credential, not an investment decision.

### Does HACD Labs endorse ForgeGuard?
HACD Labs provides the Launchpad infrastructure for HACD Stack Asset issuance. Listing on the Launchpad does not constitute an endorsement, guarantee of quality, or recommendation. Users should conduct their own research.

### Are there risks?
Yes. Please read the Risk Disclosure on the Launchpad page. Key risks include:
- AI audits are tools, not certifications of code safety
- Badge reflects audit at time of issuance — code changes are not automatically reflected
- Platform is in beta and may change
- HACD and HAC values fluctuate
- Formation cost does not determine badge market price
- No listing, liquidity, or financial outcome is assured

---

## Support

### Who do I contact for questions?
- **ForgeGuard team:** Telegram @arjun_forgeguard or arjun@forgeguard.io
- **HACD Labs Incubator:** *(Provide HACD Labs contact channel)*

### Where can I learn more about HACD Stack?
Visit [hacash.org](https://hacash.org) for documentation on HACD, HAC, and the Stack protocol.

---

> *This is a draft FAQ for review. Final parameters must be confirmed by the issuer and HACD Labs. This is not financial advice.*
