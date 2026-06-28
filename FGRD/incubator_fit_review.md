# Incubator Fit Review: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Reviewed: 2026-06-24
> Updated: 2026-06-28 (post-reviewer feedback — credential issuance model)
> Status: Draft — requires issuer confirmation

---

## Verdict

**Strong fit**

ForgeGuard presents one of the clearest HACD Stack use cases: a verified audit credential that must be unfakeable, individually traceable, and anchored in a formation event with real economic cost. The project directly leverages what HACD uniquely provides — PoW-backed containers, visible formation cost, and durable on-chain provenance — to solve a real problem (unverifiable audit claims).

Following reviewer feedback, ForgeGuard has adopted a **verified credential issuance model** (not a public token launch). ForgeGuard controls badge issuance: badges are created only after a real audit, with the audited project name, contract address, report hash, and ForgeGuard's verification signature embedded in the HACD Stack payload. This strengthens the fit — the model is native to what HACD does, and the issuer-gated approach prevents badge speculation.

---

## Why It Fits HACD

- **Credible asset origin:** Each ForgeGuard badge represents a completed, verified security audit. The credibility of that claim depends entirely on the credential being unforgeable. HACD formation — requiring a real PoW-mined container and a HAC cost — provides exactly the kind of costly signal that gives a credential weight.

- **PoW-backed formation cost:** A security badge formed through zero-cost minting is trivially faked. A badge formed through HACD Stack carries the PoW difficulty of its container and a visible HAC stack cost. This cost-of-formation is the trust mechanism.

- **Scarce HACD containers:** Each badge is tied to a specific, individually identifiable HACD unit. This creates 1:1 provenance — badge X was formed on HACD #ABEKYS, and that formation event is permanently recorded. No two badges share the same container.

- **Durable identity / state history:** Audit credentials must persist and remain verifiable long after issuance. HACD's permanent on-chain state means a ForgeGuard badge can be verified years later by tracing its formation back to the originating HACD unit.

- **Verified payload:** The HACD Stack payload mechanism allows ForgeGuard to embed the full audit record (contract address, report hash, ForgeGuard signature) directly in the credential. This makes the badge independently verifiable without trusting ForgeGuard's centralized infrastructure.

- **Issuer-gated issuance:** ForgeGuard controls badge creation — random HACD holders cannot self-form. This is appropriate for a professional credential and prevents badge speculation or misuse.

---

## What HACD Adds

- **PoW container:** Each badge is anchored to a unique, PoW-mined HACD unit. The container itself is scarce and carries difficulty history, making the badge inherently hard to counterfeit.

- **Formation cost:** The HAC stack cost creates a real economic signal. Forming a badge is a deliberate, costly act — not a click-to-mint operation. This cost is the credibility layer.

- **Payload embedding:** The HACD Stack payload mechanism allows the full audit record to be embedded on-chain — contract address, report hash, ForgeGuard verification signature. This is what makes the badge a verified credential, not just a token.

- **Asset history:** The formation event (which HACD, what cost, when formed, what payload) creates a permanent, inspectable provenance chain. Anyone can verify when and how a badge was created, and what audit it represents.

- **Issuer control:** ForgeGuard maintains control over badge issuance, ensuring every badge represents a genuine audit. This prevents random formation and maintains credential integrity.

---

## Main Concerns

1. **Badge payload implementation:** The payload schema (contract address, report hash, ForgeGuard verification) must be implemented correctly in the HACD Stack integration. This is a new technical requirement that adds engineering scope.

2. **ForgeGuard verification infrastructure:** ForgeGuard needs a cryptographic signing mechanism to produce the `forgeguard_verification` field. This infrastructure must be built and secured.

3. **Audit scope expectations:** "AI-powered security audit" could be interpreted as comprehensive security certification. ForgeGuard must clearly communicate that automated audits are a tool, not a guarantee, to avoid liability and trust erosion if an audited project is later exploited.

4. **Badge invalidation logic:** If a project's code changes after receiving a badge, is the badge still valid? The badge payload contains the original contract address and report hash, which provides some clarity, but the builder must define whether badges are versioned, re-auditable, or permanent regardless of code changes.

5. **Team size:** A 3-person team (product, ML, Solidity) is lean. On-chain formation integration plus payload schema plus verification signature infrastructure adds engineering scope. HACD Labs should assess whether the team can deliver.

6. **No existing community presence:** No X handle or community links were provided. Community-building should begin before the Launchpad launch.

---

## Resolved Concerns (via reviewer feedback)

- ~~**Supply model clarity:**~~ ✅ Resolved — demand-driven (one badge per completed audit, no fixed cap). Reviewer confirmed this is appropriate for a credential, not a speculative token.

- ~~**Open formation vs. restricted:**~~ ✅ Resolved — issuer-gated credential issuance. Only ForgeGuard can issue badges after completing a real audit. Random HACD holders cannot self-form.

- ~~**Demand-driven vs. fixed supply:**~~ ✅ Resolved — demand-driven. Supply grows with each completed audit. No artificial scarcity.

---

## Required Issuer Confirmations

- [ ] Confirm ticker: `FGRD` or preferred symbol
- [x] Confirm issuance model: verified credential issuance *(confirmed by reviewer feedback)*
- [x] Confirm supply model: demand-driven *(confirmed by reviewer feedback)*
- [x] Confirm asset type: NFT (each badge unique per audit) *(confirmed by reviewer feedback)*
- [ ] Confirm stack cost per HACD in HAC
- [ ] Confirm cost bearer: audited project or ForgeGuard treasury
- [ ] Confirm stack cost recipient: treasury, burn, lock, or split
- [ ] Confirm badge invalidation / unstacking behavior
- [ ] Confirm launch date target
- [ ] Confirm whether the 12 existing off-chain audits will be retroactively issued
- [ ] Provide X / community links
- [ ] Clarify legal / regulatory position on "security audit" language
- [ ] Confirm badge payload schema fields

---

## Recommended Next Step

**Proceed to Stack integration and payload implementation.** ForgeGuard is a strong fit for HACD Stack credential issuance. The issuance model, supply model, and asset type are now clarified. The builder should resolve the remaining confirmation items — particularly stack cost, cost bearer, and badge invalidation logic — then begin implementing the badge payload schema and ForgeGuard verification signature infrastructure. Parallel work on community presence (X account, Discord/Telegram) should begin immediately.

---

> *This is a draft fit review. Final assessment is subject to HACD Labs review. This is not financial advice.*
