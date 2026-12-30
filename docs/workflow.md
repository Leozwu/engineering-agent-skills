# Choosing a workflow

| Request | Start with | Stop when |
| --- | --- | --- |
| Review this patch | Repository engineering | Findings and verification limits are clear |
| Fix a known defect | Repository engineering | The regression is covered and relevant checks are reported |
| Evaluate an optimization | Empirical research | A measured comparison supports a verdict or identifies a blocking unknown |
| Summarize architectural options | Design two-pager | The reader can choose a direction and see its consequences |
| Investigate and implement a change | Research if the approach is uncertain, then engineering within the authorized scope | The chosen behavior has been verified or the remaining blocker is explicit |

## Carry the minimum useful evidence forward

For a substantial change, keep this information in the existing change record when documentation is in scope.

| Field | What to keep |
| --- | --- |
| Decision | Proposed change, affected scope and current alternative |
| Criteria | Authoritative source, baseline, target and conditions that must remain true |
| Evidence | Revision, command, redacted inputs, observation and strongest counterexample |
| Recommendation | Adopt, adapt, reject or escalate, with confidence and a reversal condition |
| Authority | What is already approved and any decision still owned by a person |
| Verification | Regression cases, results and untested environments |

When the user requests only an assessment, return the record in the response. Skip extra files and implementation. If a design summary follows, carry over source references and unresolved decisions. Keep full logs outside the two-page brief.

## Two-page design review

Page one explains the recommendation, scope, data ownership, representative flow and failure boundary. Page two compares viable options for up to three decisions, ordered by impact. Explain the cost of reversing each choice. Ask only for unresolved judgments.

The default headings are **第 1 页｜设计方向** and **第 2 页｜关键决策**. In Markdown these are reading sections. Verify actual pagination for Word or PDF delivery.

## Verification after implementation

Turn the smallest counterexample into a regression test when useful. Compare the result with the same inputs as the baseline. Distinguish a passing local test from an untested integration or rollout. A change to production requires its own applicable authority.
