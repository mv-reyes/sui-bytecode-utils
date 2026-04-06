#!/usr/bin/env python3
"""List deduplicated Call targets in a disassembly function."""
import re
import sys


def calls(body):
    out = []
    for ln in body:
        m = re.search(r"Call\s+([A-Za-z0-9_:]+)", ln)
        if m and m.group(1) not in out:
            out.append(m.group(1))
    return out


if __name__ == "__main__":
    with open(sys.argv[1]) as fh:
        for c in calls(fh.read().splitlines()):
            print(c)
