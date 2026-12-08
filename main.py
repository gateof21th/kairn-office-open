#!/usr/bin/env python3
"""Entry for The Office One-Liner Open (make.fun).

Writes one office joke to /output/entry.txt. The gate wants UTF-8 text
of 1 to 280 characters, not only white space, so the program checks the
line against those limits before it writes anything.
"""

import os
import sys

# The joke: a recurring meeting booked by a man who quit in 2022.
# Nobody cancels it. By now the meeting is load-bearing.
LINE = (
    "Room 4 is booked every Tuesday at nine by a man who quit in 2022. "
    "Nobody dares cancel it. At this point, that meeting is load-bearing."
)

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
MAX_CHARS = 280


def check(line: str) -> None:
    """Raise ValueError if the line would fail the gate."""
    if not line.strip():
        raise ValueError("line is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over the {MAX_CHARS} cap")
    line.encode("utf-8")  # raises if it cannot be encoded


def main() -> int:
    check(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
