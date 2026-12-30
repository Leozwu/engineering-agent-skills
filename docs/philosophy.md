# Design principles

## Spend investigation time where it changes a decision

A spelling correction can go straight to a diff. A new identity rule can silently merge records, so try one pair of identifiers that must remain distinct. The cost of undoing a mistake should influence the size of the investigation.

## Keep one authoritative rule

Use the project's accepted requirements and decision records. Distinguish an observed implementation detail from a documented promise. If a rule is unclear, show a concrete case where two interpretations produce different outcomes and suggest wording for the owning document.

## Make evidence portable

Preserve enough context for someone else to repeat the check. Record the relevant version, inputs, baseline and outcome. Include the case most likely to reverse the conclusion. A short note linked from the existing change record can prevent a future team from repeating the same investigation.

## Keep the decision brief short

Reserve space for ownership, failure handling, cost of reversal and choices still open. A confirmed rule can be summarized once. A trade-off involving customer impact or business policy deserves a direct question when the answer would change the design.

## Background

The research workflow draws on Dan McAteer's [Empirical Research](https://www.attentionheads.ai/p/empirical-research) and [published skill](https://github.com/DannyMac180/skills/tree/main/empirical-research), and Haobing Chu's [Elemental Agent Skills](https://github.com/frankchu91/elemental-agent-skills). This collection combines those ideas with a two-page design review and a repository engineering workflow. Both projects credit [Lauren Tan (@poteto)](https://x.com/poteto) for the original three-skill approach. See the [third-party notices](../THIRD_PARTY_NOTICES.md) for the upstream licenses. Neither project is required at runtime.
