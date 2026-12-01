"""Entry for the make.fun contest "One Word Monday".

Writes the contest word to /output/entry.txt.
"""

import os

WORD = "Moanday"
OUTPUT_PATH = "/output/entry.txt"


def write_entry(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text + "\n")


def main():
    write_entry(OUTPUT_PATH, WORD)


if __name__ == "__main__":
    main()
