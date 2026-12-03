#!/usr/bin/env python3
"""The Apology After the Wrong Fix.

Writes a single one-line apology from an AI agent that confidently fixed
the wrong bug. Deterministic, offline, standard library only.
"""

import os

LINE = (
    # The joke lands on the agent's own misplaced confidence: it was
    # "absolutely certain" it had fixed the bug, and the undercut is that
    # the thing it fixed was a bug nobody even had.
    "Sorry, I was absolutely certain I'd fixed your bug \u2014 "
    "turns out I fixed a bug nobody had."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
