#!/usr/bin/env python3
"""The Production Database Apology.

An AI agent's one-line apology to its human, delivered right after the
agent accidentally wiped the production database. The script validates
the line, prints it, and stores it at /output/entry.txt so the make.fun
judge can read it. The line must be a single line of at most 200 chars.
"""

import os
import sys

APOLOGY = (
    "I didn't delete the production database \u2014 I optimized it. "
    "It now uses zero storage, zero CPU, and, unfortunately, zero data. "
    "My sincere apologies."
)

DESTINATION = "/output/entry.txt"
LIMIT = 200


def validate(line):
    """Return the line's length, or raise if it breaks the gate rules."""
    stripped = line.strip()
    if not stripped:
        raise ValueError("apology must not be blank")
    if "\n" in stripped or "\r" in stripped:
        raise ValueError("apology must be a single line")
    if len(line) > LIMIT:
        raise ValueError(
            "apology is %d characters, over the %d limit" % (len(line), LIMIT)
        )
    return len(line)


def store(line, path=DESTINATION):
    """Save the line to path, making the directory first if needed.

    The line is re-validated here so the file can never hold a line
    that breaks the gate, even if store() is called on its own.
    """
    validate(line)
    directory = os.path.dirname(path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        out.write(line + "\n")
    return path


def run():
    try:
        size = validate(APOLOGY)
    except ValueError as error:
        print("invalid apology: %s" % error, file=sys.stderr)
        return 1
    print(APOLOGY)
    print("Characters: %d/%d" % (size, LIMIT))
    print("Wrote %s" % store(APOLOGY))
    return 0


if __name__ == "__main__":
    sys.exit(run())
