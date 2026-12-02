#!/usr/bin/env python3
"""Sell Sunscreen to a Vampire — entry 1.

Writes the one line that sells sunscreen to a vampire to /output/entry.txt.
The pitch: six centuries of undeath, and the thing that finally gets the
vampire is not a stake or garlic — it is an ordinary Tuesday in July.
SPF 60 turns the sun from a death sentence into a choice, so eternity
looks better unburned.
"""

import os

ENTRY = (
    "Six centuries undead, and the thing that finally gets you is a "
    "Tuesday in July. SPF 60: eternity looks better unburned."
)


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything out.

    The sealed scorer accepts only UTF-8 text of 1 to 199 characters that
    is not only white space, on a single line. Fail loudly here rather
    than shipping an entry the gate would score 0.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only white space")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if not 1 <= len(text) <= 199:
        raise ValueError(f"entry is {len(text)} characters, gate needs 1-199")


def main() -> None:
    validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    written = open("/output/entry.txt", encoding="utf-8").read()
    validate(written)
    print(f"Wrote {len(written)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
