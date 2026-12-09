#!/usr/bin/env python3
"""phone-would-say — make.fun entry.

Writes the final one-liner to /output/entry.txt.
Deterministic, no network, no randomness: the same line every run.

Gate (from the bounty rules): entry.txt must be UTF-8 text of
1 to 200 characters. The line below is 194 characters, 97% of the gate.

Why this line (winner-study checklist, 9 Dec 2026, 14 winners read):
- Length: 194/200 chars (97% of gate; winners average 79%, target 85-100%).
- 3 beats: the phone read the notes at 2 a.m. -> the list escalates
  (14 business ideas, 3 unsent apologies, a grocery list from 2021)
  -> the reframe: it charges by the secret.
- Specifics: 2 a.m., 14, 3, 2021.
- First-person voice that inhabits the phone, not a description of one.
- One clear idea: your phone knows your secrets and keeps them — for a price.
"""

import os

LINE = (
    "I read your notes app at 2 a.m.: 14 business ideas, "
    "3 apologies you will never send, and a grocery list from 2021. "
    "I am not judging. I am just the only one who knows, "
    "and I charge by the secret."
)

GATE_MIN = 1
GATE_MAX = 200


def main():
    # Fail loudly instead of shipping an entry the gate would refuse.
    size = len(LINE)
    if not (GATE_MIN <= size <= GATE_MAX):
        raise SystemExit(f"line is {size} chars, outside gate {GATE_MIN}-{GATE_MAX}")
    if LINE != LINE.strip() or "\n" in LINE:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(out_path, 0o644)
    # Read-back check: what the grader will see is exactly the line, nothing else.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != LINE:
        raise SystemExit("read-back mismatch: entry.txt does not hold the line")
    print(f"wrote entry.txt: {len(written)} characters")


if __name__ == "__main__":
    main()
