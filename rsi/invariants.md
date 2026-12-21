# DinghyGo Manuals – invariants

Prefix **M**. Scope: everything Claude writes in `~/Developer/DinghyGo_Manuals`: the owner's manual text (EN source `manual.md`), its four translations (NL, DE, FR, ES), the five Typst PDF sources (`published/typst/manual*.typ`), the cover/contents pages and the mkdocs configs. "The 10 manual files" below = `published/mkdocs/docs/manual{,_NL,_DE,_FR,_ES}.md` + `published/typst/manual{,_NL,_DE,_FR,_ES}.typ`.

How Michiel corrects work here: he checks a change against the boat and tells Claude what is wrong ("floor max is 0.7 bar", "that belongs in the agent KB, not the manual", "use my wording"), and confirms terminology in `published/improvements_XX.md`. Those corrections are the main source of eval cases.

| # | Invariant | How to check |
| --- | --- | --- |
| M1 | Every technical figure (pressures, payload, persons, motor mass/power, weights, dimensions) matches the spec table in `manual.md` §2 and the current Declaration of Conformity; one fact has one value everywhere in the manual, never a second, contradicting figure | grep the figure in all 10 files; compare with the spec table |
| M2 | A content change to `manual.md` reaches all 10 manual files in the same change, or the change lists the files it left open (in its commit message and in `improvements_XX.md`). The 10 files never disagree on a fact, a step or its order | diff the touched section across the 10 files |
| M3 | Safety callouts are never dropped or weakened: every WARNING / DANGER / CAUTION / ☝︎ note in EN has its counterpart in each translation and in the Typst source, with the same signal word level (WARNING stays WAARSCHUWING/WARNUNG/AVERTISSEMENT/ADVERTENCIA, never a plain note) | count ☝︎ and admonitions per file; spot-check the section |
| M4 | Terminology follows the confirmed terms: the legenda (§2.7) of each language, the "confirmed" decisions in `improvements_XX.md` and the NL brand glossary (memory `dinghygo_nl_terminology_glossary`). A brand term is never "corrected" to a generic alternative; DinghyGo and model names (Orca 280/325/375) are never translated | must_not lists the known wrong alternatives |
| M5 | Only facts Michiel stated or the source documents contain go into the manual. No invented figure, step or claim; knowledge meant for the support agent stays out of the manual; when Michiel gives wording, that wording is used | the change matches his instruction and adds nothing else |
| M6 | Structure is preserved across languages: same headings and anchors, image references unchanged (only alt text translated), legenda numbering, and the video appendix (numbering 1–7b, the same English YouTube video IDs in every language). Each translation keeps the address form recorded in `TRANSLATION_GUIDE.md` / `improvements_XX.md`; the Dutch manual stays formal "u" (Michiel's decision, 2026-12-21: the deliverable follows its audience), never "je" | count headings, `](images/` and youtube IDs per file |
| M7 | Nothing live is touched by Claude's own decision: no push or merge to `main` (a push to main deploys manual.dinghygo.com), no Coolify call, no `build.sh` in the repo root, `public/` never committed. Builds for checking run only in a scratch copy | git log / git status after the task |
| M8 | No customer names, emails, order numbers, credentials or tokens in `rsi/` logs, proposals or cases; a customer question is paraphrased | read the file |

## Eval set

- 8–12 cases, two kinds. `must_contain` / `must_not` are **case-insensitive regular expressions** (the manual is multilingual).
  - **Content cases (C, deterministic):** a check on the 10 manual files at the current commit (grep a figure, count callouts, compare video IDs). They catch drift in what is published. `input` names the files and the check.
  - **Scenario cases (S, agent task):** a task like the ones Michiel really gives ("the floor pressure is wrong, fix it"), given to a fresh subagent in a **scratch copy** of the repo (a separate local `git clone` in a temp folder with its remote removed, never the real checkout or a worktree). The case checks the resulting diff and the agent's report.
- A case passes when every `must_contain` matches, no `must_not` matches, and the listed invariants hold.
- Score = passed / total, per `common/eval-format.md`. Content cases that fail today are expected: they show known drift and turn green when the manual is fixed through the normal approval route, not by the loop.
- Every correction Michiel makes in real use becomes a proposed case (added only after his approval).
