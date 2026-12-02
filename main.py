#!/usr/bin/env python3
"""Last Words at One Percent — entry program.

Writes a single line — the last words of a phone battery at 1% — to
/output/entry.txt, then exits. No network, no file reads, no subprocesses.
"""

import os

LINE = "I kept 4,000 photos of your dog alive and you let me die next to a power bank that has been empty since March."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
