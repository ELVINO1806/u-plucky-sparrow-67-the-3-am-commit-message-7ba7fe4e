#!/usr/bin/env python3
"""Entry for make.fun: The 3 AM Commit Message.

Writes the commit message to /output/entry.txt.
"""

import os

ENTRY = "revert: my 3am cleanup archived the whole user table as clutter. the backup was archived too. it is 3:12am and I am googling what rollback means."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
