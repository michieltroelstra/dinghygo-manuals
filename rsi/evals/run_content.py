#!/usr/bin/env python3
"""Deterministic checker for RSI content cases (kind: content).

Reads rsi/evals/cases/*.yaml, runs every case with kind: content against the
10 manual files at the current checkout, prints one line per case and writes
a JSON fragment to stdout with --json. Read-only: it never changes a file.

Patterns are case-insensitive regular expressions (see rsi/invariants.md).
Per-file patterns: `all` applies to every file, a language key (EN, NL, DE,
FR, ES) only to that language's .md and .typ file.
"""
import glob
import json
import os
import re
import sys

import yaml

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
MD = "published/mkdocs/docs/manual{}.md"
TYP = "published/typst/manual{}.typ"
LANGS = {"EN": "", "NL": "_NL", "DE": "_DE", "FR": "_FR", "ES": "_ES"}
FLAGS = re.I | re.M


def manual_files(formats=("md", "typ")):
    out = []
    for lang, suf in LANGS.items():
        if "md" in formats:
            out.append((lang, "md", MD.format(suf)))
        if "typ" in formats:
            out.append((lang, "typ", TYP.format(suf)))
    return out


def read(rel):
    with open(os.path.join(ROOT, rel), encoding="utf-8") as f:
        return f.read()


def patterns(block, lang):
    if not block:
        return []
    return list(block.get("all", [])) + list(block.get(lang, []))


def check_patterns(case):
    problems = []
    for lang, _fmt, rel in manual_files(case.get("formats", ["md", "typ"])):
        text = read(rel)
        for p in patterns(case.get("file_must_contain"), lang):
            if not re.search(p, text, FLAGS):
                problems.append(f"{rel}: missing /{p}/")
        for p in patterns(case.get("file_must_not"), lang):
            m = re.search(p, text, FLAGS)
            if m:
                line = text.count("\n", 0, m.start()) + 1
                problems.append(f"{rel}:{line}: has /{p}/")
    return problems


YT = re.compile(r"(?:watch\?v=|youtu\.be/)([A-Za-z0-9_-]{11})")


def check_video_ids(case):
    """Core clips: identical IDs in every file. Per-language clip rows
    (case['language_specific_rows'], e.g. 5a-v2) must exist in each file but
    may use a language-specific upload."""
    special = case.get("language_specific_rows", [])
    rows = case.get("required_rows", [])
    problems = []

    def core_ids(text):
        ids = set()
        for line in text.splitlines():
            if any(re.search(rf"\b{re.escape(r)}\b", line) for r in special):
                continue
            ids.update(YT.findall(line))
        return ids

    ref_rel = MD.format("")
    ref = core_ids(read(ref_rel))
    for _lang, _fmt, rel in manual_files(case.get("formats", ["md", "typ"])):
        text = read(rel)
        ids = core_ids(text)
        if ids != ref:
            miss = sorted(ref - ids)
            extra = sorted(ids - ref)
            problems.append(f"{rel}: core video IDs differ from {ref_rel} (missing {miss}, extra {extra})")
        if rel.endswith(".md"):  # the PDF sources number clips automatically
            for r in rows + special:
                if not re.search(rf"^\|\s*{re.escape(r)}\s*\|.*youtu", text, re.M):
                    problems.append(f"{rel}: no video row {r}")
    return problems


CALLOUT = {
    "md": re.compile(r"☝|^(!!!|\?\?\?)", re.M),
    "typ": re.compile(r"#(warning|danger|caution|advice|note)\b"),
}


def check_callout_parity(case):
    problems = []
    for fmt, tmpl in (("md", MD), ("typ", TYP)):
        ref_rel = tmpl.format("")
        ref = len(CALLOUT[fmt].findall(read(ref_rel)))
        for lang, suf in LANGS.items():
            if lang == "EN":
                continue
            rel = tmpl.format(suf)
            n = len(CALLOUT[fmt].findall(read(rel)))
            if n != ref:
                problems.append(f"{rel}: {n} safety callouts vs {ref} in {ref_rel}")
    return problems


CHECKS = {
    "patterns": check_patterns,
    "video_ids": check_video_ids,
    "callout_parity": check_callout_parity,
}


def main():
    results = []
    for path in sorted(glob.glob(os.path.join(ROOT, "rsi/evals/cases/*.yaml"))):
        with open(path, encoding="utf-8") as f:
            case = yaml.safe_load(f)
        if case.get("kind") != "content":
            continue
        problems = CHECKS[case.get("check", "patterns")](case)
        results.append({"id": case["id"], "passed": not problems,
                        "invariants": case.get("invariants", []), "problems": problems})
    if "--json" in sys.argv:
        print(json.dumps(results, indent=2, ensure_ascii=False))
    else:
        for r in results:
            print(f"{r['id']} {'PASS' if r['passed'] else 'FAIL'}")
            for p in r["problems"]:
                print(f"    {p}")


if __name__ == "__main__":
    main()
