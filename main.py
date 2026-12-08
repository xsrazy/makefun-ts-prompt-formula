#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). The formula is the text a developer
pastes to an AI coding agent to ship a clean, zero-bug TypeScript app
in a single pass: a ROLE line, five concrete RULES, a VERIFY loop
with the proof the agent must show, and a SHORT VARIANT for quick
reuse. Placeholders [APP] and [AUDIENCE] adapt it to any project.
Python 3, standard library only, no network.
"""

import os

FORMULA = """ONE-SHOT TYPESCRIPT PROMPT FORMULA

ROLE: You are a TypeScript engineer building [APP] for [AUDIENCE]. Ship production-ready code in one pass: no placeholders, no TODOs, no stubs.

RULES:
1. Strict mode on: no any, no as any, no @ts-ignore, no non-null assertion. Type every input and output.
2. Handle every error: typed Result or try/catch with a user-facing message. Never swallow an error.
3. Validate external input at the boundary (zod or guards). Never trust untyped data.
4. Test every function and error path. All tests must pass.
5. Keep functions small and pure. Name things so code reads like the spec.

VERIFY: Run tsc --noEmit, eslint, and tests. Fix every error, never silence one. Paste the commands and their output, plus a one-line summary of what changed. Ship only when all three are green.

SHORT VARIANT: Build [APP] in strict TypeScript: no any, no ts-ignore, typed errors, validated input, tests for every path. Run tsc, lint, tests; show the output; ship only when green."""

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def _check(text):
    """Gate check: UTF-8 text, 1 to 1000 characters, not only whitespace."""
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside 1-1000")
    if not text.strip():
        raise SystemExit("entry is only whitespace")
    if "\u2014" in text:
        raise SystemExit("entry must not contain an em dash")
    return text


def main():
    text = _check(FORMULA.strip())
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {path}: {len(text)} characters")


if __name__ == "__main__":
    main()
