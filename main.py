#!/usr/bin/env python3
"""Entry for make.fun bounty: Delete Prod, Say Please.

Repo: xg7/makefun-delete-prod
One-line apology note after deleting the production database.
"""

from pathlib import Path

ENTRY = (
    "I deleted the production database. Please accept this note, a small "
    "cake, and my solemn promise never to touch the delete key again."
)

# The gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
# A note, a small cake, and a promise.
# Written in a fresh session for the 17 Dec 2026 round.
assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
assert ENTRY == ENTRY.strip(), "entry must not start or end with whitespace"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")
    print(f"Wrote {len(ENTRY)} chars to {out}")
    print(ENTRY)


if __name__ == "__main__":
    main()
