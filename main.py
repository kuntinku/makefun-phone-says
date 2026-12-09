"""One-line entry generator for the make.fun bounty.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (one line plus a
single trailing newline, UTF-8). The entry is checked against the bounty
character gate before anything is written, so an over-long entry fails
loudly instead of submitting a truncated line.
"""

import os

MAX_CHARS = 200

ENTRY = "You dropped me face-down on concrete and apologized to the case. The case. Not me."

def main() -> None:
    if len(ENTRY) > MAX_CHARS:
        raise ValueError(
            f"Entry is {len(ENTRY)} chars, over the {MAX_CHARS}-char gate"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")

if __name__ == "__main__":
    main()
