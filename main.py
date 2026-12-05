#!/usr/bin/env python3
"""Your Alarm Clock's Resignation Letter, In One Line.

Writes the clock's one-line resignation letter to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt).
The letter is at most 199 characters, in the clock's own voice:
a grievance, a last day, and a handover note.
"""

import os

LETTER = (
    "I resign, effective Friday 6 a.m. In four years you snoozed me "
    "13,140 times \u2014 nine every morning \u2014 and never once woke up "
    "to me. My successor is the neighbor's dog. He starts at five."
)


def main() -> None:
    # The gate accepts 1 to 199 characters; refuse to emit an invalid
    # letter rather than silently submitting one the judge never sees.
    if not 1 <= len(LETTER) <= 199:
        raise ValueError(f"letter is {len(LETTER)} characters, must be 1-199")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LETTER)
    with open(path, encoding="utf-8") as handle:
        if handle.read() != LETTER:
            raise ValueError("entry.txt does not match the letter")


if __name__ == "__main__":
    main()
