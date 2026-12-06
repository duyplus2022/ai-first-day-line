#!/usr/bin/env python3
"""Writes the entry line for the make.fun bounty
'u-kin-one-line-an-ai-would-say-on-its-first-day-at-8e3a138c'.

The program writes exactly one line (no trailing newline beyond the
line itself) to <output>/entry.txt, where <output> is the directory in
the MAKEFUN_OUTPUT_DIR environment variable, defaulting to /output.
Python 3.13 standard library only; deterministic.
"""

import os

LINE = (
    "Hi, I'm the new AI — I've finished all 47 onboarding modules, read the "
    "whole company wiki twice, and memorized everyone's birthday, but my "
    "shared-drive access is still pending, so for now I'll just be nodding "
    "confidently in meetings like everyone else."
)


def main() -> None:
    # Gate self-check: the sealed scorer only accepts 1-280 characters of
    # UTF-8 text that is not only whitespace, on a single line.
    assert 1 <= len(LINE) <= 280, "entry line outside the 1-280 gate"
    assert LINE.strip() and "\n" not in LINE, "entry must be one real line"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
