#!/usr/bin/env python3
"""The Dinner Table Argument Line -- entry program.

Writes a single line (one unpopular food opinion) to the output
directory. No network, no randomness, no clock. The line is a fixed
constant, so two runs produce byte-identical output.
"""
import os
import sys

LINE = "If your eggs need hot sauce, you didn't cook eggs, you cooked a cry for help."


def check_line(line):
    """Self-check gate: LINE must be 1-180 chars, UTF-8, non-empty."""
    if not line or not line.strip():
        raise SystemExit("GATE FAIL: LINE is empty")
    if not 1 <= len(line) <= 180:
        raise SystemExit("GATE FAIL: LINE is %d chars, must be 1-180" % len(line))
    line.encode("utf-8")
    return True


def main(argv):
    check_line(LINE)
    if len(argv) > 1:
        out = argv[1]
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out = os.path.join(out_dir, "entry.txt")
    os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE)
    with open(out, encoding="utf-8") as f:
        if f.read() != LINE:
            raise SystemExit("GATE FAIL: entry.txt does not match LINE")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
