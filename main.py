"""One-Shot TypeScript Prompt Formula — entry program.

Writes a reusable prompt formula to /output/entry.txt: a developer
hands it to an AI coding agent to ship a clean TypeScript app in
one shot. Gate: UTF-8 text, 1 to 1000 characters.
"""

import os

FORMULA = """Build [APP]: [one-line purpose]. TypeScript only, strict mode (strict, noUncheckedIndexedAccess), Node 22, [FRAMEWORK].
Non-negotiables:
1. No escape hatches: no any, no @ts-ignore, no non-null assertion without a comment proving it safe.
2. Every failure is a typed Result or an AppError with a code; nothing is caught and swallowed, and no promise is left unhandled.
3. Tests first with Vitest: unit tests for all domain logic, one integration test per endpoint or screen in [CORE FLOWS], each test named after the behaviour it proves.
4. Layers point inward: domain (pure, no I/O), app (use cases), infra (adapters).
Before you call it shipped, run tsc --noEmit, eslint . and the full test suite, paste the real output of each, and list anything you could not verify. If a gate fails, fix it and rerun. Never report done without the output."""


def main() -> None:
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} characters"
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote entry.txt ({len(text)} characters)")


if __name__ == "__main__":
    main()
