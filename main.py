#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage — make.fun entry.

Writes one original one-line excuse to <output>/entry.txt: a single line,
126 characters, plain UTF-8. Deterministic by construction: no input, no
network, no randomness, no clock — the same bytes on every run.
"""

import os
import sys

EXCUSE = (
    "The cron job I wrote to clean up old sessions cleaned up the "
    "sessions table, the users table, and \u2014 briefly \u2014 my will to live."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # No trailing newline: the file must hold exactly the one line, and a
    # newline would add a byte the one-line contract does not ask for.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(EXCUSE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
