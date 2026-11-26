"""Funniest Sign on a Haunted Server Room Door.

Writes the entry line byte-identically to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output) and prints it to stdout. No network, no file reads,
no secrets -- the entry is a fixed string.
"""

ENTRY = "If the servers whisper your name, log a ticket. Do not reply. Do not make eye contact."

import os
import sys


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    sys.stdout.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
