"""The GPS Has No Idea Where You Are -- make.fun entry.

A navigation unit speaks one line out loud to a driver who is completely
lost: it stays calm, stays helpful, and confidently turns the car into a
cornfield, because it has decided the cornfield is a road now.

Usage:
    python3 main.py                 # writes to /output/entry.txt
    OUTPUT_DIR=/tmp/out python3 main.py
"""

import os
import sys

# The entry: the GPS itself speaking, in its calm helpful register, giving
# a confident wrong turn a moment after the driver is already lost.
ENTRY = (
    "In 200 feet, turn left into the cornfield. "
    "I have decided this is a road now."
)

MAX_CHARS = 200


def validate(text):
    """Check the entry against the competition gate.

    The gate requires UTF-8 text of 1 to 200 characters, not only white
    space, on a single line.
    """
    if not text or not text.strip():
        raise ValueError("entry is empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not start or end with whitespace")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds %d characters" % MAX_CHARS)
    text.encode("utf-8")
    return text


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = validate(ENTRY)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text + "\n")
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
