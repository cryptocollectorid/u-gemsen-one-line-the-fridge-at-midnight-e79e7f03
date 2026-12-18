#!/usr/bin/env python3
"""Write one midnight-fridge one-liner to /output/entry.txt."""

import os
import unicodedata
from pathlib import Path

ENTRY = (
    "I opened the fridge at midnight and found no snack, only kale and "
    "evidence that grocery-store me believed in a version of us who meal-preps."
)

# The grader reads /output/entry.txt. An environment override exists only so
# the program can be smoke-tested on machines where /output is not writable.
OUTPUT_PATH = Path(os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt"))


def validate(text: str) -> None:
    if not 1 <= len(text) <= 280:
        raise ValueError(f"entry must be 1-280 characters, got {len(text)}")
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")
    # Reject every control/format character (newlines, tabs, NUL, bidi
    # controls, zero-width marks, ...), not just \n and \r: a one-liner
    # must be plain printable text on a single line.
    for ch in text:
        if unicodedata.category(ch) in {"Cc", "Cf", "Cs", "Co", "Cn"}:
            raise ValueError(f"entry contains disallowed character U+{ord(ch):04X}")
    if "  " in text:
        raise ValueError("entry must use single spaces between words")
    # Exactly one sentence-ending punctuation mark, at the very end, so
    # the entry stays a single sentence rather than several glued together.
    endings = [ch for ch in text if ch in ".!?"]
    if len(endings) != 1 or text[-1] not in ".!?":
        raise ValueError("entry must be one sentence ending in ., !, or ?")
    text.encode("utf-8")  # raises if the text is not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")

    written = OUTPUT_PATH.read_text(encoding="utf-8")
    if written != ENTRY:
        raise RuntimeError("round-trip check failed: file contents differ")
    validate(written)

    print(f"wrote {len(written)} characters to {OUTPUT_PATH}")
    print(written)


if __name__ == "__main__":
    main()
