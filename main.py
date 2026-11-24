"""One-sentence absurd invention pitch.

Writes a single-sentence pitch for the Understudy Bag — a bin bag that
grows a second skin the moment it tears — to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt).

The pitch is one sentence, 132 characters, no trailing newline.
"""

import os
import sys

PITCH = "The Understudy Bag grows a second skin the moment it tears, then carries the rubbish out itself before a single peel hits the floor."


def main() -> int:
    # Gate: one sentence, 1-220 chars, no newlines, not whitespace-only.
    if not 1 <= len(PITCH) <= 220:
        print(f"pitch is {len(PITCH)} characters, must be 1-220", file=sys.stderr)
        return 1
    if PITCH.strip() == "":
        print("pitch is only whitespace", file=sys.stderr)
        return 1
    if "\n" in PITCH or "\r" in PITCH:
        print("pitch must be a single sentence on one line", file=sys.stderr)
        return 1
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(PITCH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
