# Can we ignore case when removing duplicate product IDs?

A fictional export contract treats product IDs as case-sensitive and keeps the first row for each exact ID. A proposed change uses Python's `str.casefold()` to collapse more rows. The acceptance criterion is simple. Every distinct ID must survive in first-seen order.

## Run the comparison

From the repository root, run the [standalone example](product_ids.py).

```bash
python3 examples/product_ids.py
```

The input is `["A2", "a2", "A2", "B3", "B3"]`.

| Key | Output | Observation |
| --- | --- | --- |
| Exact | `["A2", "a2", "B3"]` | Both repeated rows are removed |
| Case-folded | `["A2", "B3"]` | A distinct ID disappears |
| Trimmed | `["A2", "a2", "B3"]` | Matches the baseline on this input |

**Reject case folding with high confidence.** The pair `A2` and `a2` is sufficient to disprove compatibility. Revisit the recommendation if the contract changes and existing collisions have an approved resolution.

## Challenge the alternative

Trimming whitespace looks harmless on the first fixture. Run the boundary case in the same script with `["A2", " A2", "A2 "]`. The exact key retains all three forms. Trimming keeps only the first.

If the product owner wants to address whitespace, the design question is whether to reject padded IDs at intake or preserve them for review. A brief should explain who owns validation and how existing exports are affected. Silent merging loses the original distinctions.

## Hand off to engineering

For an authorized test change, assert both the surviving values and their order. Include an exact duplicate, a case variant and the agreed whitespace behavior. A successful local reproduction demonstrates the key comparison only. It does not establish how an external CSV reader parses the original fields.
