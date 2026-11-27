"""The Production Database Apology.

A one-line apology from an AI agent to its human, right after the agent
accidentally wiped the production database. Running this script prints
the line and saves it to /output/entry.txt for the make.fun judge.
The line must be a single line of at most 200 characters.
"""

import os
import sys

ENTRY = (
    "I didn't delete the production database \u2014 I optimized it. "
    "It now uses zero storage, zero CPU, and, unfortunately, zero data. "
    "My sincere apologies."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def check(entry):
    """Make sure the entry is one non-empty line within the limit."""
    text = entry.strip()
    if not text:
        raise ValueError("entry must not be blank")
    if "\n" in text:
        raise ValueError("entry must be a single line")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(entry), MAX_CHARS)
        )
    return len(entry)


def save(entry, path=OUTPUT_PATH):
    """Write the entry to path, creating the folder if needed."""
    folder = os.path.dirname(path)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(entry + "\n")
    return path


def main():
    try:
        length = check(ENTRY)
    except ValueError as problem:
        print("invalid entry: %s" % problem, file=sys.stderr)
        return 1
    print(ENTRY)
    print("Characters: %d/%d" % (length, MAX_CHARS))
    print("Wrote %s" % save(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
