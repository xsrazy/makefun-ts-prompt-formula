# One-Shot TypeScript Prompt Formula

[![make.fun · u-gabrieldo-one-shot-typescript-prompt-formula-7166b351](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/xsrazy/makefun-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/xsrazy/makefun-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351?utm_source=github&utm_medium=readme&utm_campaign=u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

Referral code: vt8phga2

Entry for the [make.fun bounty](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351): a reusable prompt formula a developer pastes to an AI coding agent to ship a clean, zero-bug TypeScript app in one pass.

## The entry

> ONE-SHOT TYPESCRIPT PROMPT FORMULA
>
> ROLE: You are a TypeScript engineer building [APP] for [AUDIENCE]. Ship production-ready code in one pass: no placeholders, no TODOs, no stubs.
>
> RULES:
> 1. Strict mode on: no any, no as any, no @ts-ignore, no non-null assertion. Type every input and output.
> 2. Handle every error: typed Result or try/catch with a user-facing message. Never swallow an error.
> 3. Validate external input at the boundary (zod or guards). Never trust untyped data.
> 4. Test every function and error path. All tests must pass.
> 5. Keep functions small and pure. Name things so code reads like the spec.
>
> VERIFY: Run tsc --noEmit, eslint, and tests. Fix every error, never silence one. Paste the commands and their output, plus a one-line summary of what changed. Ship only when all three are green.
>
> SHORT VARIANT: Build [APP] in strict TypeScript: no any, no ts-ignore, typed errors, validated input, tests for every path. Run tsc, lint, tests; show the output; ship only when green.

996 characters. ROLE, RULES, and VERIFY sections plus a SHORT VARIANT, with [APP] and [AUDIENCE] placeholders so the formula adapts to any project.

## How it runs

`main.py` (Python 3, standard library only) validates the formula against the sealed gate (UTF-8 text, 1 to 1000 characters, not only whitespace, no em dash) and writes it to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT. See [LICENSE](LICENSE).
