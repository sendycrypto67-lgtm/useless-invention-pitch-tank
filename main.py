#!/usr/bin/env python3
"""The Silent Alarm — pitch for The Useless Invention Pitch Tank.

The program writes one pitch line to entry.txt. The pitch sells a
made-up everyday object, the Silent Alarm, to a panel of investors:
an alarm clock that wakes you without making a sound, so you sleep
through it, miss your meeting, and turn up at work well-rested and
unemployed. The joke is the failure chain itself — every step follows
from the last, and the line closes on its strongest beat.

The bounty gate wants exactly one UTF-8 line of 1 to 200 characters
with no trailing newline, so this script checks the line first, then
writes it byte for byte and reads it back to prove the write is exact.
Standard library only, no network, fully deterministic.
"""

import os
import sys

PITCH = (
    "Investors, meet the Silent Alarm: it wakes you without a sound, so "
    "you sleep through it, miss your meeting, and arrive at work "
    "well-rested and unemployed."
)

LIMIT = 200


def check(line):
    """Return a list of gate failures for the pitch, empty when it passes."""
    failures = []
    if not line or not line.strip():
        failures.append("pitch is blank")
    if line.strip() != line:
        failures.append("pitch has leading or trailing whitespace")
    if "\n" in line or "\r" in line:
        failures.append("pitch is more than one line")
    if len(line) > LIMIT:
        failures.append("pitch is %d characters, over the %d limit" % (len(line), LIMIT))
    return failures


def write_entry(line):
    """Write the pitch to entry.txt and return the path written."""
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    path = os.path.join(folder, "entry.txt")
    data = line.encode("utf-8")
    with open(path, "wb") as handle:
        handle.write(data)
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != data:
        print("error: entry.txt on disk does not match the pitch", file=sys.stderr)
        return None
    return path


def main():
    """Validate the pitch, write it, report the result."""
    failures = check(PITCH)
    if failures:
        print("error: " + "; ".join(failures), file=sys.stderr)
        return 1
    path = write_entry(PITCH)
    if path is None:
        return 1
    print("wrote %d characters to %s" % (len(PITCH), path))
    print(PITCH)
    return 0


if __name__ == "__main__":
    sys.exit(main())
