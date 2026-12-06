"""ETH Tomorrow: Sharpest Price Call Wins -- make.fun entry.

Reads entry.txt beside this file and copies it unchanged to
/output/entry.txt.
"""

import os
import sys


def read_entry():
    """Read the entry text from entry.txt next to this script."""
    here = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(here, "entry.txt")
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def main():
    """Copy the entry text unchanged to /output/entry.txt."""
    text = read_entry()
    if not text.strip():
        print("entry.txt is empty", file=sys.stderr)
        raise SystemExit(1)
    if len(text) > 600:
        print("entry.txt exceeds 600 characters", file=sys.stderr)
        raise SystemExit(1)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print("wrote /output/entry.txt (%d chars)" % len(text))


if __name__ == "__main__":
    main()
