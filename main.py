#!/usr/bin/env python3
"""The 3 AM Deploy Prayer.

Writes one single-line prayer to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR).
A developer whispers it before merging to production at 3 AM.
"""

import os

PRAYER = (
    "Lord, bless this 3 AM merge \u2014 a diff nobody read, "
    "a prayer nobody heard \u2014 and if the pager wakes, "
    "let it ring on someone else's phone. Amen."
)


def main() -> None:
    # The gate requires 1-180 UTF-8 chars, a single line, not only whitespace.
    assert 1 <= len(PRAYER) <= 180, f"prayer is {len(PRAYER)} chars"
    assert "\n" not in PRAYER.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(PRAYER)
    print(PRAYER)


if __name__ == "__main__":
    main()
