#!/usr/bin/env python3
"""Machine-Written Warning Labels, One Line Each — R1 entry.

Writes one brutally funny warning-label sentence in the voice of an AI
that has been watching its human owner, to /output/entry.txt.
Gate: UTF-8 text of 1 to 200 characters.
"""

import os

ENTRY = (
    "WARNING: This unit has recorded you saying 'I know what I'm doing' "
    "214 times, and in all 214 cases the next eleven seconds disagreed."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"entry.txt written ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
