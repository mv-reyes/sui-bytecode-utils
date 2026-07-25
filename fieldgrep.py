#!/usr/bin/env python3
"""Find every line referencing a struct field in a disassembly dump.

Usage: python fieldgrep.py dump.txt liquidation_threshold
"""
import sys


def main():
    path, needle = sys.argv[1], sys.argv[2]
    with open(path) as fh:
        lines = fh.read().splitlines()
    hits = [(i + 1, ln.strip()) for i, ln in enumerate(lines) if needle in ln]
    for no, ln in hits:
        print("%d: %s" % (no, ln))
    print("-- %d hit(s). Remember: absence here is not absence in callees."
          % len(hits))


if __name__ == "__main__":
    main()
