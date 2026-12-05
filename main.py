#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line -- the honest review a cat would give its human --
to /output/entry.txt, per the make.fun program/v1 harness.

The line is a review in the cat's own voice: praise for the food service,
a zero for the closed-door policy, and the twist -- the 3am screaming was
never about going through the door, only about having the choice.
"""

import os

ENTRY = (
    "Five stars for the food, zero for the door: "
    "I screamed at 3am till he opened it, then left "
    "\u2014 I only wanted the choice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text)
    # Verify what actually landed on disk matches the entry exactly:
    # no trailing newline, no encoding surprise, still one line.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == text, "written file differs from the entry"
    assert 1 <= len(written) <= 120, "written file breaks the 120-char gate"
    print(f"Wrote {len(written)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
