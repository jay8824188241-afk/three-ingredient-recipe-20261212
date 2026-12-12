#!/usr/bin/env python3
"""Emit a three-ingredient recipe that punches far above its grocery bill.

The dish is assembled from its measured parts rather than stored as one
opaque blob, so the ingredient count and the character gate can both be
checked before anything is written.
"""

import sys
from pathlib import Path

# Exactly three things to buy; the noodle water is a by-product, not a fourth.
PANTRY = ("60g butter", "40g white miso", "200g hot udon")

GATE_MAX = 160


def compose() -> str:
    butter, miso, udon = PANTRY
    # Order matters: browning first builds the nutty base, the starchy
    # noodle water then emulsifies miso-butter into a lacquer, not a puddle.
    return (
        f"Brown {butter} till nutty, whisk in {miso}, gloss {udon} "
        "with noodle water until lacquered: caramel-salty silk, "
        "izakaya-rich in 8 minutes."
    )


def check_gate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > GATE_MAX:
        raise ValueError(f"entry is {len(line)} chars, gate allows {GATE_MAX}")
    if len(PANTRY) != 3:
        raise ValueError("recipe must name exactly three ingredients")


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    line = compose()
    check_gate(line)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"wrote {len(line)}/{GATE_MAX} chars to {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
