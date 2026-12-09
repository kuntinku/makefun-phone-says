#!/usr/bin/env python3
"""The Funniest Thing Your Phone Would Say - make.fun entry.

Writes one funny line to /output/entry.txt, in the phone's own voice:
what it would say about being dropped face-down and watching its
owner apologize to the case instead of to it.
"""

import os

ENTRY = (
    "You dropped me face-down on concrete and apologized to the case. "
    "The case. Not me."
)

# The competition gates entry.txt at 1-200 characters (line + newline).
# Enforced here so an over-long line fails loudly at build time,
# not silently on the server.
MAX_CHARS = 200


def main() -> None:
    line = ENTRY.strip()
    # The gate counts the whole file: line plus its trailing newline.
    text = line + "\n"
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry is {len(text)} chars with newline, gate allows 1-{MAX_CHARS}"
        )
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
