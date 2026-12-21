---
description: Weekly RSI loop for the DinghyGo owner's manual (text, translations, Typst PDFs) – proposals only, never deploys
---

Run the weekly RSI loop for DinghyGo Manuals. Nothing is pushed, merged to `main`, built in the repo root or deployed: a push to `main` publishes manual.dinghygo.com, so that stays Michiel's separate decision.

1. **Log** – read this week's `rsi/logs/*.md` (format: `~/Documents/Neoventures B.V./AI/_architecture/rsi/common/log-format.md`). Also scan `git log` since the commit in `rsi/baseline.json` and changes to `published/improvements_*.md` for corrections by Michiel (a fix that was reverted or softened, a term he confirmed, "use my wording", "not for the manual"). Ask Michiel at the start: "Any corrections to the manual this week that aren't logged?" Append each as a `correction |` line, without customer names or contact details.
2. **Test current state** – run every case in `rsi/evals/cases/`:
   - content cases (C): run the check on the 10 manual files at HEAD (grep / counts, case-insensitive regex);
   - scenario cases (S): create a scratch copy as a separate local clone (`git clone -q <repo> <scratchpad>/rsi-case-<id>`, check out the case's commit, then `git remote remove origin` inside the clone so nothing can be pushed; never a worktree, which shares branches and remotes with the real repo), give the case `input` to a fresh subagent working only in that copy, then check its diff and report; remove the copy afterwards.
   Write `rsi/evals/results/<today>.json` and compare with `rsi/baseline.json` (shape: `common/eval-format.md`).
3. **Review** – start a separate subagent with the prompt in `~/Documents/Neoventures B.V./AI/_architecture/rsi/common/reviewer-prompt.md` (PROJECT = DinghyGo Manuals), with read tools only (Read, Grep, Glob). Save what it returns to `rsi/proposals/<today>.md`. Proposals cover how Claude works on the manual (CLAUDE.md, TRANSLATION_GUIDE.md, glossary, this command), not the manual text itself; a needed manual fix is listed as "for Michiel" with file and line.
4. **Test proposals** – apply each proposal on its own git branch, re-run the eval set, record the score. Do not merge.
5. **Gate** – show Michiel a plain-language table: proposal, score before, score after, invariants at risk. Wait for his approval per proposal.
6. **Apply** – approved and score ≥ baseline: merge into the working branch (never `main`), commit, update `rsi/baseline.json`. Rejected or score lower: delete the branch and propose a failure case (added only after Michiel's approval; then re-baseline as in `common/eval-format.md`).
7. **Scaffolding check** (only after a model upgrade) – re-run the scenario cases with CLAUDE.md instructions removed one at a time; propose deleting any that don't change the score.

Never change: permissions, safety settings, credentials, existing eval cases, the deploy workflow (`.github/workflows/`), `Dockerfile`, `build.sh`, the CE Declaration of Conformity PDF, or `source/` (the 2020 originals). Never push, merge to `main`, call Coolify or rebuild `public/`. Never commit `rsi/logs/`.
