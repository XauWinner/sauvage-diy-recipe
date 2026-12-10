#!/usr/bin/env python3
"""Sauvage at Home: One DIY Recipe — make.fun program/v1 entrypoint.

Writes one short DIY recipe (an original inspired-by formula, not the
commercial Dior formula) to /output/entry.txt.

Sealed gate: UTF-8 text, 1-1000 characters, not only whitespace.
This program asserts the gate before writing and exits non-zero if the
text is outside it.
"""

import os
import sys

ENTRY = """DIY Sauvage — inspired-by, not the commercial formula. One 30 ml EDT (~10%).

TOP — bergapten-free Calabrian bergamot EO 24 drops: bright citrus opening.
HEART — Sichuan pepper EO 6 drops, lavender EO 12 drops, star anise EO 4 drops: peppered floral spice.
BASE — ambroxan 10% solution 8 drops, vanilla absolute 10 drops: musky amber warmth.

1. Measure with a glass pipette into a dark glass bottle: 64 drops = ~3.2 ml concentrate.
2. Top up with perfumer's alcohol (96%) to 30 ml at ~10% EDT.
3. Macerate 14 days, cool and dark; shake daily. Chill 24 h, filter through a coffee filter.
4. Rest 48 h, decant into a spray bottle, label with the date, then wear 2 sprays on pulse points; avoid sun 12 h after spraying.

Safety: patch-test inner arm 24 h before wearing; alcohol is flammable — no flame or heat nearby; mix with ventilation; store upright, cool and dark, away from children."""

MIN_CHARS = 1
MAX_CHARS = 1000


def check_gate(text: str) -> None:
    """Guard for the sealed gate: 1-1000 chars, not only whitespace."""
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        raise SystemExit(
            f"gate failed: entry is {len(text)} chars, must be "
            f"{MIN_CHARS}-{MAX_CHARS}"
        )
    if not text.strip():
        raise SystemExit("gate failed: entry is only whitespace")


def main() -> int:
    text = ENTRY
    check_gate(text)
    out_dir = "/output"
    try:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
    except OSError as exc:
        print(f"error: cannot write entry: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
