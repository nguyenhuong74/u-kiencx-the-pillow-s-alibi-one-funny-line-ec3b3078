#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Writes one funny line (127 characters, within the 160-character gate)
to /output/entry.txt: the pillow defending itself for making its owner
late. The line is fixed and hand-written, so every run produces
byte-identical output.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The alibi itself, in the pillow's own aggrieved voice: a night of
# drool, an unwashed pillowcase, and one sick day taken with the owner
# still on top of it.
LINE = (
    "I held his drooling head all night in a pillowcase he hasn't "
    "washed since March, so I took one sick day — with him still on me."
)


def validate(line: str) -> None:
    """Enforce the gate: UTF-8 text, 1 to 160 characters, not only space."""
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if not line.strip():
        raise ValueError("line must not be only whitespace")
    line.encode("utf-8")  # raises if not encodable


def main() -> None:
    validate(LINE)
    # Create /output if the grader's sandbox has not made it yet.
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # No trailing newline: the file holds exactly the line.
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
