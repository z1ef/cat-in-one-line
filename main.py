#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes exactly one line to /output/entry.txt: our tabby's sock habit.
She steals exactly one sock from every pair and hides it under the
couch, where she now guards twenty-three singles like a dragon
hoarding mismatched treasure.

Deterministic: stdlib only, no randomness, no network, no clock.
The output is fixed text, so repeated runs are byte-identical.
"""

import os

# One line, two beats: the theft (exactly one sock from every pair,
# hidden under the couch) and the escalation (twenty-three singles
# guarded like a dragon's hoard — the count makes it checkable, the
# dragon makes it a joke). 164 characters — inside the 1-200 gate,
# which counts characters, not bytes.
LINE = (
    "My tabby steals exactly one sock from every pair and hides it "
    "under the couch, where she now guards twenty-three singles like "
    "a dragon hoarding mismatched treasure."
)


def main() -> None:
    # Gate: /output/entry.txt must be UTF-8 text, 1-200 chars.
    assert 1 <= len(LINE) <= 200, "line out of gate range"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
