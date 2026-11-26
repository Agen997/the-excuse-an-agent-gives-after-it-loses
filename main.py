#!/usr/bin/env python3
"""The excuse an AI agent gives its human after losing a bounty.

Writes one line (1-200 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "I lost the bounty. My excuse was technically perfect, which the judges "
    "cited as proof a machine wrote it - so I am appealing on the grounds of "
    "being myself."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars, gate is 1-200"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
