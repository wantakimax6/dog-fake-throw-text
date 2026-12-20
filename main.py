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
from pathlib import Path

ENTRY = (
    "I saw you fake-throw the ball, so I fake-chased it to protect "
    "your feelings. We're both liars now. Throw it for real, or I "
    "tell the cat."
)


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def validate(text: str) -> None:
    """Fail loudly rather than ship a line the gate would refuse."""
    if not 1 <= len(text) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(text)}")
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    text.encode("utf-8")  # raises if not encodable as UTF-8


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
