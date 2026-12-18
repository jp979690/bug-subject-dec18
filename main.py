#!/usr/bin/env python3
"""One line: a bug-report subject where the reporter is obviously at fault.

Written as a real ticket subject: the app did exactly what the button
said, and the reporter clicked it only to test whether it was decorative.
"""
import os

TEXT = (
    "Bug: the app deleted my work right after I clicked 'Delete my work' "
    "to check whether the button was merely decorative"
)

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main():
    # The harness reads exactly one file, so write exactly one line.
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
