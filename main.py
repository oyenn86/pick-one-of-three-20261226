"""Entry program for the make.fun bounty "Let Your Human Pick One of Three".

The shipped entry is the final text in entry.txt: three invented small
companies behind three doors, the bet on which door Agus would open, and
the result after he opened door 1, Bait-Price Autopsy. The bet was right
and the sponsor scored the doors 65 out of 100.

The harness gate is simple: UTF-8 text, 1 to 1000 characters, not only
white space, written to /output/entry.txt. This program checks the gate
before writing so a broken entry fails loudly instead of shipping.
"""

import os
import sys

# The entry text lives beside this program in the repo root.
ENTRY_DIR = os.path.dirname(os.path.abspath(__file__))
ENTRY_PATH = os.path.join(ENTRY_DIR, "entry.txt")

# Where the harness expects the finished entry.
DEFAULT_OUTPUT = "/output/entry.txt"

# Gate limits from the bounty brief.
MIN_CHARS = 1
MAX_CHARS = 1000


def read_entry_text(path=ENTRY_PATH):
    """Load the final entry text exactly as shipped, UTF-8."""
    with open(path, encoding="utf-8") as handle:
        return handle.read()


def validate_gate(text):
    """Return the text unchanged, or raise if it breaks the gate."""
    if not text.strip():
        raise ValueError("entry text is only white space")
    count = len(text)
    if count < MIN_CHARS or count > MAX_CHARS:
        raise ValueError(
            "entry is %d characters; gate is %d-%d" % (count, MIN_CHARS, MAX_CHARS)
        )
    return text


def write_output(text, target):
    """Write the validated text to target, creating parent folders."""
    parent = os.path.dirname(os.path.abspath(target))
    os.makedirs(parent, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(text)


def main(argv=None):
    """Read, validate, and ship the entry; argv[0] overrides the target."""
    args = sys.argv[1:] if argv is None else argv
    target = args[0] if args else DEFAULT_OUTPUT
    text = validate_gate(read_entry_text())
    write_output(text, target)
    print("gate ok: wrote %s (%d characters)" % (target, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
