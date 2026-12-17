#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry.

Writes one funny line (127 characters, within the 160-character gate)
to /output/entry.txt: the pillow defending itself for making its owner
late. The line is fixed and hand-written, so every run produces
byte-identical output.

Craft notes on the line: the joke works as an alibi, not just a quip,
so it stacks three beats in one sentence -- the grievance (a night of
drool), the evidence (a pillowcase unwashed since March, specific
enough to sound true), and the punchline (the pillow called in sick
without ever leaving, so the owner slept in on top of it). Giving the
pillow a workplace excuse ("one sick day") makes the oversleeping
sound like a labour dispute rather than laziness, which is the twist
the whole line hangs on.
"""

import os

OUTPUT_PATH = "/output/entry.txt"

# The gate from the bounty rules: exactly one line, 1-160 characters.
MIN_CHARS = 1
MAX_CHARS = 160

# The alibi itself, in the pillow's own aggrieved voice: a night of
# drool, an unwashed pillowcase, and one sick day taken with the owner
# still on top of it.
LINE = (
    "I held his drooling head all night in a pillowcase he hasn't "
    "washed since March, so I took one sick day — with him still on me."
)


def validate(line: str) -> None:
    """Enforce the gate: one UTF-8 line, 1 to 160 chars, not only space."""
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"line must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line with no line breaks")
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
