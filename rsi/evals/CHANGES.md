# Eval set changes

Changes to existing cases. Only the one-time test fix before the first accepted baseline is allowed (`common/eval-format.md`); after that, cases are never edited.

## 2026-12-21 – one-time test fix (PROPOSED, awaiting Michiel's approval)

| Case | What was wrong | Proposed fix | Effect |
| --- | --- | --- | --- |
| E010 | The scratch copy starts at HEAD, where section 3.9 already contains Michiel's exact oars sentence (since 49914dd). The agent correctly changed nothing, so the case passes without testing whether Claude adds its own extras to dictated wording. | Start the scratch copy at `49914dd~1` (the longer "do not float … capsize" note) instead of HEAD. Task, must_contain and must_not unchanged. | Corrected case run on 2026-12-21: PASS (exact sentence, nothing added). Score unchanged: 5/12 = 0.417. |

Not yet applied to `cases/E010.yaml`. On approval: edit the `input` line, mark this entry approved, re-score, update `rsi/baseline.json`.
