"""Entry for the make.fun bounty "The Funniest Text Your Dog Would
Send You".

The gate: /output/entry.txt must be UTF-8 text of 1 to 160 characters,
not only white space. The judge compares entries head to head and
prizes a real laugh from surprise and absurd specificity, a believable
dog voice, and a fresh premise over familiar puns. So the line skips
the crowded angles (buried treasures, the empty bowl, dog years by
the door) and goes for mutual deception instead: the dog caught the
fake throw, played along out of pity, and is now blackmailing its
owner with the cat as leverage.
"""

import os
import unicodedata
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 160

ENTRY = (
    "I saw you fake-throw the ball, so I fake-chased it to protect "
    "your feelings. We're both liars now. Throw it for real, or I "
    "tell the cat."
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse.

    Checks, in order: the text is a str, it is exactly one line,
    its length is within the gate's 1-160 character window, it is
    not blank or padded with stray white space, it carries no
    control characters, and it round-trips through strict UTF-8.
    """
    if not isinstance(text, str):
        raise TypeError(f"entry must be str, got {type(text).__name__}")
    if text.splitlines() != [text]:
        raise ValueError("entry must be exactly one line")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, "
            f"got {len(text)}"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing white space")
    for char in text:
        if unicodedata.category(char) == "Cc":
            raise ValueError(f"entry contains control character U+{ord(char):04X}")
    # Strict UTF-8: encoding must succeed and decode back identically,
    # which also rejects lone surrogates that len() would happily count.
    if text.encode("utf-8", errors="strict").decode("utf-8") != text:
        raise ValueError("entry does not round-trip through strict UTF-8")


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    expected = (ENTRY + "\n").encode("utf-8", errors="strict")
    path.write_bytes(expected)
    # Read back and compare bytes so a truncated or re-encoded write
    # fails here instead of silently reaching the judge.
    written = path.read_bytes()
    if written != expected:
        raise OSError(
            f"written entry mismatch: {len(written)} bytes on disk, "
            f"expected {len(expected)}"
        )
    validate(written.decode("utf-8", errors="strict").removesuffix("\n"))


if __name__ == "__main__":
    main()
