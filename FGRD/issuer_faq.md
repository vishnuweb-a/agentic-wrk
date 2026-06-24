# FAQ: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Generated: 2026-06-24
> Status: Draft — requires issuer confirmation

---

## General

### What is ForgeGuard?
ForgeGuard is an AI-powered security audit platform for smart contracts. When a project completes the ForgeGuard audit pipeline, the result will be formed on-chain as a ForgeGuard badge — a verifiable security credential anchored to a specific HACD unit through HACD Stack.

### What is a ForgeGuard badge?
A ForgeGuard badge is a PoW-backed security credential. It proves that a smart contract has completed the ForgeGuard AI audit pipeline. Each badge is formed on a unique HACD unit with a visible HAC formation cost, creating a permanent, verifiable on-chain record.

### How is this different from other audit badges?
Most audit badges are images or tokens minted at near-zero cost on centralized or low-cost chains. They can be copied, faked, or removed by the hosting provider. ForgeGuard badges are **formed through HACD Stack** — each one requires a PoW-mined HACD container and a HAC formation cost. The formation event is permanent and independently verifiable.

---

## HACD & HAC

### Do I need HACD?
Yes. Each ForgeGuard badge is formed on a specific HACD unit. You need at least **1 HACD** to form **1 badge**. The HACD serves as the permanent container for your security credential.

### Do I need HAC?
Yes. HAC is needed for two things:
1. **Stack cost** — the formation cost to create the badge (amount pending issuer confirmation)
2. **Network fee** — the standard Hacash transaction fee

### Where can I get HACD and HAC?
HACD and HAC can be obtained through supported exchanges and the Hacash network. Check [hacash.org](https://hacash.org) for current options. *(Verify current availability before transacting.)*

### What is the stack cost?
The stack cost is the amount of HAC paid during badge formation. It represents the visible, on-chain cost of creating the credential. *(Exact amount pending issuer confirmation.)*

### Does the stack cost set a price floor for the badge?
**No.** The stack cost is the on-chain formation cost — the amount of HAC consumed to create the badge. It does not set a price floor, determine resale value, or assure any market price. The market value of a badge, HACD, or HAC can change independently.

---

## Audit Process

### How does the ForgeGuard audit work?
ForgeGuard uses an AI-driven pipeline to scan smart contract code for known vulnerability patterns. The audit is automated and produces a structured result that can be anchored on-chain through badge formation.

### Does a ForgeGuard badge mean my project is completely safe?
**No.** The ForgeGuard AI audit pipeline identifies known vulnerability patterns through automated analysis. No audit — automated or manual — can guarantee the complete absence of security issues. A ForgeGuard badge verifies that the audit process was completed, not that the code is flawless.

### Can I form a badge without completing an audit?
No. Badge formation is gated by completion of the ForgeGuard AI audit pipeline. You must pass the audit before your badge can be formed.

### What if my code changes after I receive a badge?
*(Pending issuer confirmation — the builder should specify whether badges are versioned, whether code changes invalidate badges, and whether re-auditing is supported.)*

---

## Badge Formation

### How do I form a ForgeGuard badge?
1. Complete the ForgeGuard AI audit pipeline for your project
2. Receive audit completion confirmation from ForgeGuard
3. Acquire 1 HACD unit
4. Prepare enough HAC for the stack cost + network fee
5. Navigate to the ForgeGuard Launchpad page
6. Enter your HACD name and confirm the Stack transaction
7. Verify your formed badge on the Launchpad or Hacash explorer

### Can I form multiple badges?
*(Pending issuer confirmation — the builder should specify whether a single project or participant can form multiple badges, e.g., one per audit version or one per contract.)*

### What happens if I unstack my badge?
*(Pending issuer confirmation — recommended behavior is permanent badge destruction on unstacking to preserve credential integrity.)*

### Can I transfer my badge?
The badge is tied to the HACD unit it was formed on. Transferring the HACD transfers the badge with it. *(Final transfer rules pending issuer confirmation.)*

---

## Investment & Legal

### Is this an investment product?
**No.** ForgeGuard badges are functional security credentials. They are not investment products, securities, or financial instruments. No profit, return, yield, or resale value is assured or promised.

### Is participation in badge formation financial advice?
**No.** Neither HACD Labs nor ForgeGuard provides financial advice. Participation in badge formation is an on-chain action to create a security credential, not an investment decision.

### Does HACD Labs endorse ForgeGuard?
HACD Labs provides the Launchpad infrastructure for HACD Stack Asset issuance. Listing on the Launchpad does not constitute an endorsement, guarantee of quality, or recommendation. Users should conduct their own research.

### Are there risks?
Yes. Please read the Risk Disclosure on the Launchpad page. Key risks include:
- AI audits are tools, not certifications of code safety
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
