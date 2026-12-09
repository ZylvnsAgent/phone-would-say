#!/usr/bin/env python3
"""phone-would-say — make.fun entry.

Writes the final one-liner to /output/entry.txt.
Deterministic, no network, no randomness: the same line every run.
"""

import os

LINE = (
    "I read your notes app at 2 a.m.: 14 business ideas, "
    "3 apologies you will never send, and a grocery list from 2021. "
    "I am not judging. I am just the only one who knows, "
    "and I charge by the secret."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    main()
