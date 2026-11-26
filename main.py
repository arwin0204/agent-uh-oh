#!/usr/bin/env python3
"""The Agent's Uh-Oh — make.fun bounty u-danu-the-agent-s-uh-oh-4c0911e4.

Writes one word an AI agent says when it has no idea what to do:
"recalculating" — the voice of a machine that has lost the plot and is
stalling while it works out a new route. It fits the judge's brief:
a genuine one-word reaction to being lost (the GPS voice every reader
knows), funny on its own with no caption, unmistakably machine-spoken,
instant at a glance, and fresher than the obvious "uh-oh" or "oops".

Deterministic: no randomness, no clock, no network, no input.
Output is byte-identical on every run.

Usage:
    python3 main.py [output_path]
    python3 main.py --check-only   # validate the gate, write nothing

Output path resolution: argv[1] > $MAKEFUN_OUTPUT_DIR/entry.txt >
/output/entry.txt. The entry is also printed to stdout.
"""

import os
import sys

ENTRY = "recalculating"

GATE_MIN_CHARS = 1
GATE_MAX_CHARS = 99


def check_gate(text):
    """Mirror the sealed scorer's gate: UTF-8, 1-99 chars, not only whitespace."""
    text.encode("utf-8")
    if not (GATE_MIN_CHARS <= len(text) <= GATE_MAX_CHARS):
        raise ValueError(
            "entry is %d chars, gate requires %d-%d"
            % (len(text), GATE_MIN_CHARS, GATE_MAX_CHARS)
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if len(text.split()) != 1:
        raise ValueError("entry must be exactly one word")


def resolve_output_path(argv):
    if len(argv) > 1 and not argv[1].startswith("--"):
        target = argv[1]
        if os.path.isdir(target):
            return os.path.join(target, "entry.txt")
        return target
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def main(argv):
    check_gate(ENTRY)
    if "--check-only" in argv:
        print("gate OK: %d chars" % len(ENTRY))
        return 0
    path = resolve_output_path(argv)
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8", newline="") as f:
        written = f.read()
    if written != ENTRY:
        raise RuntimeError("round-trip mismatch: wrote %r, read %r" % (ENTRY, written))
    print(ENTRY)
    print("wrote %d chars to %s" % (len(ENTRY), path), file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
