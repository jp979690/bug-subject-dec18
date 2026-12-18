#!/usr/bin/env python3
# Revision: line sharpened, gate limit re-checked, and the button kept decorative.
"""One line: a bug-report subject line where the reporter is obviously at fault."""
import os

TEXT = "Bug: the app deleted my work right after I clicked 'Delete my work' to check whether the button was merely decorative"

# The gate counts the trailing newline, so keep one character spare.
assert len(TEXT) + 1 <= 200
assert "\n" not in TEXT


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
