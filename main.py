"""Let Your Human Pick One of Three Companies - entry program.

Writes the shipped entry text to /output/entry.txt after checking the gate:
UTF-8 text of 1 to 1000 characters, not only white space.

FINAL: entry.txt holds the whole official text returned after Agus opened
door 1, Bait-Price Autopsy (the bet was right; sponsor score 65/100).
982 characters, inside the 1-1000 gate.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")
TARGET = "/output/entry.txt"
MAX_CHARS = 1000


def load_entry(path=SOURCE):
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def check(text):
    if not text.strip():
        raise ValueError("entry is only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-{MAX_CHARS}")
    return text


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    target = argv[0] if argv else TARGET
    text = check(load_entry())
    parent = os.path.dirname(target)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {target} ({len(text)} characters)")


if __name__ == "__main__":
    main()
