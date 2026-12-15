#!/usr/bin/env python3
"""Write the inspired-by perfume recipe to /output/entry.txt.

An original kitchen recipe built only from the public note pyramid
(blackcurrant/pear; iris/jasmine/orange blossom; praline/vanilla/
patchouli/tonka). Every ingredient is weighed in grams and the
batch sums to exactly 30.0 g.
"""

import os

HEADER = "Inspired-by, original recipe from public notes only — 30.0g batch. "
TOP = "Top: blackcurrant absolute 0.6g, pear accord 1.2g. "
HEART = "Heart: iris butter 0.9g, jasmine absolute 1.5g, orange blossom absolute 1.2g. "
BASE = "Base: praline accord 2.4g, vanilla absolute 1.8g, patchouli oil 0.9g, tonka absolute 1.2g. "
CARRIER = "Carrier: perfumer's alcohol 18.3g (11.7g oils + 18.3g = 30.0g). "
STEPS = (
    "Mix base in a glass beaker, stir in heart, then top; add alcohol "
    "slowly, stir 1 minute. Seal in a dark bottle, shake daily, macerate "
    "3-4 weeks cool and dark; rest 48h, filter through coffee paper into "
    "a spray bottle. "
)
SAFETY = (
    "Patch test first: dab inner elbow, wait 24h, stop if redness or "
    "itching; keep away from eyes and flame."
)
PARTS = (HEADER, TOP, HEART, BASE, CARRIER, STEPS, SAFETY)


def build_entry() -> str:
    """Assemble the recipe in pyramid order: top, heart, base."""
    return "".join(PARTS)


TEXT = build_entry()

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")
MAX_CHARS = 800


def describe(text: str) -> str:
    """One-line summary of the recipe, for local debugging only."""
    words = text.split()
    return f"{len(words)} words, {len(text)} chars, 30.0g batch"


def validate(text: str) -> str:
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"entry is {len(text)} chars, must be 1-{MAX_CHARS}")
    text.encode("utf-8")
    return text


def main() -> None:
    os.umask(0o022)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    text = validate(TEXT)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
