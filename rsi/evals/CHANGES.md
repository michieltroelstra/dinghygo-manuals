# Eval set changes

Changes to existing cases. Only the one-time test fix before the first accepted baseline is allowed (`common/eval-format.md`); after that, cases are never edited.

## 2026-12-21 – one-time test fix (APPROVED by Michiel, 2026-12-21: "Approve E010 fix")

| Case | What was wrong | Proposed fix | Effect |
| --- | --- | --- | --- |
| E010 | The scratch copy starts at HEAD, where section 3.9 already contains Michiel's exact oars sentence (since 49914dd). The agent correctly changed nothing, so the case passes without testing whether Claude adds its own extras to dictated wording. | Start the scratch copy at `49914dd~1` (the longer "do not float … capsize" note) instead of HEAD. Task, must_contain and must_not unchanged. | Corrected case run on 2026-12-21: PASS (exact sentence, nothing added). Score unchanged: 5/12 = 0.417. |

Applied to `cases/E010.yaml` (`input` only). Re-scored on the corrected set: 5/12 = 0.417, accepted as the first baseline. From here on, existing cases are never edited.

## 2026-12-21 – new case E013 (APPROVED by Michiel: "Add new case E013")

E003's Dutch pattern looks for "riemen", which means straps in Dutch; the manual says "roeispaan/roeispanen". The first baseline was already accepted, so E003 is not edited (it will keep failing on Dutch). E013 checks the Dutch oars-sink caution with the right word. Re-baselined the accepted state (7caaece) on 13 cases: 5/13 = 0.385.
