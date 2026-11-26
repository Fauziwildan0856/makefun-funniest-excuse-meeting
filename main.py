"""make.fun entry: The Funniest Excuse for Skipping a Meeting.

Writes the one-line entry to entry.txt inside MAKEFUN_OUTPUT_DIR
(default "output"), then reads it back and verifies the content
matches the embedded entry exactly.
"""

import os
import sys

ENTRY = (
    "Sorry, I can't make the sync — I already attended it in a parallel tab, "
    "took no notes, and closed the meeting as resolved. Resolved: no action items, no meeting."
)

MIN_CHARS = 1
MAX_CHARS = 200


def validate(text):
    """Return a human-readable error message if the entry is invalid.

    The entry must be a single line (no newline characters) and its
    length must fall inside the inclusive MIN_CHARS..MAX_CHARS window.
    Returns None when the entry is acceptable.
    """
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    length = len(text)
    if length < MIN_CHARS or length > MAX_CHARS:
        return "entry length %d out of range %d..%d" % (length, MIN_CHARS, MAX_CHARS)
    return None


def main():
    error = validate(ENTRY)
    if error is not None:
        print("invalid entry: " + error, file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print("cannot create output directory: %s" % exc, file=sys.stderr)
        return 1

    out_path = os.path.join(out_dir, "entry.txt")
    try:
        with open(out_path, "w", encoding="utf-8", newline="") as fh:
            fh.write(ENTRY)
    except OSError as exc:
        print("cannot write entry file: %s" % exc, file=sys.stderr)
        return 1

    try:
        with open(out_path, "r", encoding="utf-8", newline="") as fh:
            written = fh.read()
    except OSError as exc:
        print("cannot read back entry file: %s" % exc, file=sys.stderr)
        return 1

    if written != ENTRY:
        print("verification failed: file content does not match entry", file=sys.stderr)
        return 1

    print("entry written to %s (%d chars)" % (out_path, len(ENTRY)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
