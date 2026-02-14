#!/usr/bin/env python3
"""Extract a function body from a Move disassembly dump."""
import re
import sys

FUNC_RE = re.compile(r"^(?:public(?:\(friend\))?\s+)([A-Za-z0-9_]+)")


def extract(lines, name):
    start = None
    for i, ln in enumerate(lines):
        m = FUNC_RE.match(ln)
        if m and m.group(1) == name:
            start = i
            break
    if start is None:
        return None
    end = len(lines)
    for j in range(start + 1, len(lines)):
        if FUNC_RE.match(lines[j]):
            end = j
            break
    return lines[start:end]


def main():
    path, name = sys.argv[1], sys.argv[2]
    with open(path) as fh:
        lines = fh.read().splitlines()
    body = extract(lines, name)
    if body is None:
        sys.exit("function not found: %s" % name)
    print("\n".join(body))


if __name__ == "__main__":
    main()
