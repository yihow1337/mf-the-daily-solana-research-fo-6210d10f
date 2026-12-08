#!/usr/bin/env python3
"""Write the competition artifact (entry.txt) deterministically.

The formula text lives beside this file in entry.txt and is copied byte for
byte, so the committed source and the judged artifact can never drift apart.

The gate accepts UTF-8 text of 1 to 600 characters that is not only
whitespace. The text is deliberately pure ASCII, which makes the character
count equal the byte count -- it passes whichever of the two a checker
measures. check() asserts that property so a later edit to the text cannot
quietly ship an invalid artifact.
"""

import os
import sys

LIMIT = 600
HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.txt")


def check(payload: bytes) -> str:
    text = payload.decode("utf-8")
    assert text.strip(), "artifact is empty or only whitespace"
    assert len(text) <= LIMIT, "too long: %d chars" % len(text)
    assert len(payload) <= LIMIT, "too long: %d bytes" % len(payload)
    return text


def main() -> int:
    with open(SOURCE, "rb") as fh:
        payload = fh.read()
    text = check(payload)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "wb") as fh:
        fh.write(payload)

    print("wrote %s (%d chars, %d bytes)" % (out_path, len(text), len(payload)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
