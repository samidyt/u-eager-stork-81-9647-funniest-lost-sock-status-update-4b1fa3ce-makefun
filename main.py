#!/usr/bin/env python3
"""make.fun entry: Funniest Lost Sock Status Update.

Writes one status update (<=120 chars) in the voice of a lost sock
to /output/entry.txt.
"""

import os

ENTRY = "Day 40 inside the trombone case. Dark, smells like brass, and my twin got promoted to dish rag. Lucky me."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
