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
# Pinned so any accidental edit to LINE fails loudly instead of
# silently shipping a shorter line that still passes the 1-200 gate.
EXPECTED_LEN = 194


def validate_line(line):
    """Fail loudly instead of shipping an entry the gate would refuse."""
    size = len(line)
    if not (GATE_MIN <= size <= GATE_MAX):
        raise SystemExit(f"line is {size} chars, outside gate {GATE_MIN}-{GATE_MAX}")
    if size != EXPECTED_LEN:
        raise SystemExit(f"line is {size} chars, expected exactly {EXPECTED_LEN}")
    if line != line.strip() or "\n" in line:
        raise SystemExit("line must be a single line with no surrounding whitespace")
    # Gate counts characters, but the file is read back as UTF-8 bytes;
    # the line is pure ASCII, so byte length must equal character length.
    if len(line.encode("utf-8")) != size:
        raise SystemExit("line must be pure ASCII so bytes == characters")


def write_entry(line, out_dir):
    """Write the line to <out_dir>/entry.txt, world-readable, verified.

    Plain open() + explicit chmod (no temp-file dance): the grader
    runs as another user and must be able to read the file (mode 0644).
    Returns the path written, after a read-back check against the line.
    """
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(out_path, 0o644)
    # Read-back check: what the grader will see is exactly the line, nothing else.
    with open(out_path, encoding="utf-8") as f:
        written = f.read()
    if written != line:
        raise SystemExit("read-back mismatch: entry.txt does not hold the line")
    return out_path


def main():
    validate_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = write_entry(LINE, out_dir)
    print(f"wrote {out_path}: {len(LINE)} characters")


if __name__ == "__main__":
    main()
