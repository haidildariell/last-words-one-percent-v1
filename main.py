"""Last Words at One Percent — writes the winning one-liner to /output/entry.txt."""

import os

LINE_PARTS = [
    "I kept 4,000 photos of your dog alive",
    "and you let me die next to a power bank",
    "that has been empty since March.",
]
LINE = " ".join(LINE_PARTS)


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry("/output/entry.txt", LINE)


if __name__ == "__main__":
    main()
