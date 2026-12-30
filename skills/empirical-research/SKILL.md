---
name: empirical-research
description: Evaluate whether a feature, architecture change, dependency or optimization is worth pursuing. Use for contested engineering choices, uncertain benefits and claims that need measurement. Skip routine edits, straightforward lookups and decisions already settled by applicable rules.
---

# Empirical research

Answer the engineering question with the smallest useful investigation. Keep each verdict tied to a specific proposal and scope. Respect the user's request, repository instructions and existing approvals throughout.

## Define the decision before checking results

1. Name the proposed change, the people or systems affected and what keeping current behavior would cost. Include a simpler alternative when it could achieve the same outcome.
2. Locate the relevant requirements, accepted decisions, tests and previous attempts. Cite a path and section, revision or version for each constraint. Distinguish binding rules, observed behavior and assumptions. Use the project's existing documents, even if there is no dedicated goals file.
3. Specify the expected benefit, baseline, pass threshold and what must remain true. A concrete behavioral example can be a stronger measure than a percentage. Label a suggested target as provisional. If the baseline is unknown, measure it first. Never invent an approved threshold.
4. State what would disqualify the proposal. Set a small budget proportional to the cost of reversing the change. For example, allow one source check, one comparison and one attempt to overturn the result.

## Gather and challenge evidence

- Start with a check that could eliminate an option. Inspect the governing contract, a previous revert or a minimal reproduction. A binding constraint can settle a question. Check its scope and any approved exceptions.
- Compare baseline and candidate on the same inputs where feasible. Use authorized, isolated fixtures. For performance claims, repeat representative workloads and report variation, environment and sample size. Preserve the measurements for both the goal and its guardrails.
- Test the strongest reason your leading answer could be wrong. Try a boundary input, an alternative explanation or a failure introduced by the proposed fix. If a variant looks promising, verify it before recommending adoption.
- Separate actual observations from interpretation. Identify unrun tests and failed lookups as unknowns. Bound any claim of absence to the sources searched. Stop when the extra check settles the decision or the budget expires.
- Do not use production data, modify shared systems, incur external costs or extend the user's authorization just to obtain stronger evidence.

## Report one verdict per proposal

| Verdict | When to use it |
| --- | --- |
| **Adopt** | The proposal clears the stated threshold and preserves the applicable constraints within the tested scope. |
| **Adapt** | A tested modification meets the criteria. Specify exactly how it differs from the original. |
| **Reject** | A verified constraint or observed failure rules out the proposal as stated. |
| **Escalate** | Missing evidence, authority or a policy trade-off could change the result and the available checks cannot settle it. Identify the smallest next check or one concrete human decision. |

Lead with the verdict, confidence and reason. Give the strongest counterevidence, remaining uncertainty and the observation that would change the call. When no check succeeded, explain the limitation and escalate. A favorable verdict carries no additional authority to implement or release.

For a substantial decision, use the existing change record, research note or decision log when documentation is in scope. Otherwise return a concise record in the response. Include the question, source references, predeclared criteria, reproducible commands or inputs, observed results and unresolved risks. Redact sensitive data. Propose reusable rule wording separately for recurring gaps and identify where it belongs. Leave policy edits to the authorized process.

When a design brief is requested, pass the evidence and unresolved choices to `design-two-pager`. For authorized implementation, carry the proven constraints and regression cases into `repo-engineering-workflow`. If those skills are unavailable, provide the same handoff directly. Do not require another review for work already approved.

## Credits

This workflow draws on [Dan McAteer's Empirical Research](https://github.com/DannyMac180/skills/tree/main/empirical-research) and [Haobing Chu's Elemental Agent Skills](https://github.com/frankchu91/elemental-agent-skills). See [third-party notices](THIRD_PARTY_NOTICES.md) for both MIT licenses.
