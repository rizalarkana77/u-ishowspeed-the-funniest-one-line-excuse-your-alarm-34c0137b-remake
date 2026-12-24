# SPDX-License-Identifier: MIT
"""One excuse from an alarm clock that woke everyone but you.

The alarm pleads its case with witnesses: it rang loud enough
to wake the neighbors, the cat, and a car alarm outside. The
only creature it failed to move is its owner, who still calls
it broken. The defense rests on the whole street being awake.
"""

import os
import sys

LIMIT = 160

# The beats of the excuse, in the order the alarm pleads them.
CLAIM = "I woke your neighbors"
TWIST = "your cat, and a car alarm outside"
PUNCH = "you're the only one still calling me broken."


def build_text() -> str:
    """Assemble the claim, the twist, and the punch."""
    return f"{CLAIM}, {TWIST} \u2014 {PUNCH}"


def validate(text: str) -> str:
    """Enforce the gate: one line, within the limit, beats intact."""
    if "\n" in text or "\r" in text:
        raise ValueError("one line only")
    if not 0 < len(text) <= LIMIT:
        raise ValueError(f"length {len(text)} outside 1..{LIMIT}")
    if "http" in text or "@" in text:
        raise ValueError("no links or handles")
    for beat in (CLAIM, TWIST, PUNCH):
        if beat not in text:
            raise ValueError(f"beat missing from text: {beat}")
    if "neighbors" not in text or "cat" not in text:
        raise ValueError("the excuse needs its witnesses")
    if not text.endswith("calling me broken."):
        raise ValueError("the laugh must land in the last words")
    return text


def main() -> int:
    text = validate(build_text())
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text + "\n")
    print(f"wrote {len(text)}/{LIMIT} chars to {path}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
