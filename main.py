#!/usr/bin/env python3
"""Delete Prod, Say Please — a one-line apology note for make.fun.

Writes the apology to /output/entry.txt so the bounty runner can grade it.
"""

import os

APOLOGY = (
    "I deleted the production database. Please accept this note, a small "
    "cake, and my solemn promise never to touch the delete key again."
)

MIN_LEN = 1
MAX_LEN = 200


def check_length(text: str) -> None:
    if not MIN_LEN <= len(text) <= MAX_LEN:
        raise ValueError(f"entry must be {MIN_LEN}-{MAX_LEN} chars, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")


def write_entry(text: str, target: str = "/output/entry.txt") -> None:
    check_length(text)
    os.makedirs(os.path.dirname(target), exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)


def main() -> None:
    write_entry(APOLOGY)
    print(f"Wrote {len(APOLOGY)} characters to /output/entry.txt")
    print(APOLOGY)


if __name__ == "__main__":
    main()
