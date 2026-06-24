# Incubator Fit Review: ForgeGuard

> HACD Labs Incubator — Cohort 2
> Reviewed: 2026-06-24
> Status: Draft — requires issuer confirmation

---

## Verdict

**Strong fit**

ForgeGuard presents one of the clearest HACD Stack use cases: a security credential that must be unfakeable, individually traceable, and anchored in a formation event with real economic cost. The project directly leverages what HACD uniquely provides — PoW-backed containers, visible formation cost, and durable on-chain provenance — to solve a real problem (unverifiable audit claims). This is not a project searching for a reason to use HACD; the asset design is native to what HACD does.

---

## Why It Fits HACD

- **Credible asset origin:** Each ForgeGuard badge represents a completed security audit. The credibility of that claim depends entirely on the credential being unforgeable. HACD formation — requiring a real PoW-mined container and a HAC cost — provides exactly the kind of costly signal that gives a credential weight.

- **PoW-backed formation cost:** A security badge formed through zero-cost minting is trivially faked. A badge formed through HACD Stack carries the PoW difficulty of its container and a visible HAC stack cost. This cost-of-formation is the trust mechanism.

- **Scarce HACD containers:** Each badge is tied to a specific, individually identifiable HACD unit. This creates 1:1 provenance — badge X was formed on HACD #ABEKYS, and that formation event is permanently recorded. No two badges share the same container.

- **Durable identity / state history:** Audit credentials must persist and remain verifiable long after issuance. HACD's permanent on-chain state means a ForgeGuard badge can be verified years later by tracing its formation back to the originating HACD unit.

- **Community participation around Stack lots:** Projects seeking ForgeGuard badges actively participate in the formation process — they must acquire HACD, pay the stack cost, and trigger formation. This creates visible, community-driven credential issuance rather than top-down badge distribution.

---

## What HACD Adds

- **PoW container:** Each badge is anchored to a unique, PoW-mined HACD unit. The container itself is scarce and carries difficulty history, making the badge inherently hard to counterfeit.

- **Formation cost:** The HAC stack cost creates a real economic signal. Forming a badge is a deliberate, costly act — not a click-to-mint operation. This cost is the credibility layer.

- **Asset history:** The formation event (which HACD, what cost, when formed) creates a permanent, inspectable provenance chain. Anyone can verify when and how a badge was created.

- **Community formation:** Badge issuance becomes a participatory event. Projects earning a ForgeGuard audit actively form their badge on-chain, creating a visible formation moment that the community can witness and verify.

---

## Main Concerns

1. **Supply model clarity:** The builder has not yet specified total supply, HACD lot count, or stack cost. The economic design is undetermined. This must be resolved before proceeding to Launchpad.

2. **Audit scope expectations:** "AI-powered security audit" could be interpreted as comprehensive security certification. ForgeGuard must clearly communicate that automated audits are a tool, not a guarantee, to avoid liability and trust erosion if an audited project is later exploited.

3. **Badge invalidation logic:** If a project's code changes after receiving a badge, is the badge still valid? The builder must define whether badges are versioned, re-auditable, or permanent regardless of code changes.

4. **Demand-driven vs. fixed supply:** If badges are formed on-demand (one per audit completed), supply is unbounded. This may weaken the scarcity narrative. If supply is fixed, there must be a mechanism for prioritization. The builder must decide.

5. **Team size:** A 3-person team (product, ML, Solidity) is lean. On-chain formation integration adds engineering scope. HACD Labs should assess whether the team can deliver the Stack integration alongside ongoing platform development.

6. **No existing community presence:** No X handle or community links were provided. Community-building should begin before the Launchpad launch.

---

## Required Issuer Confirmations

- [ ] Confirm ticker: `FGRD` or preferred symbol
- [ ] Confirm asset type: strict NFT or SFT with badge tiers
- [ ] Confirm supply model: fixed cap or demand-driven (uncapped)
- [ ] Confirm HACD lot count and units per lot
- [ ] Confirm stack cost per HACD in HAC
- [ ] Confirm stack cost recipient: treasury, burn, lock, or split
- [ ] Confirm badge invalidation / unstacking behavior
- [ ] Confirm launch date target
- [ ] Confirm launch method: open formation or restricted to ForgeGuard-audited projects
- [ ] Confirm whether the 12 existing off-chain audits will be retroactively formed
- [ ] Provide X / community links
- [ ] Clarify legal / regulatory position on "security audit" language

---

## Recommended Next Step

**Proceed to Stack Design.** ForgeGuard is a strong fit for HACD Stack issuance. The builder should resolve the 12 confirmation items above — particularly supply model, stack cost, and badge invalidation logic — then move to `stack_design.md` to formalize the formation rules. Parallel work on community presence (X account, Discord/Telegram) should begin immediately.

---

> *This is a draft fit review. Final assessment is subject to HACD Labs review. This is not financial advice.*
