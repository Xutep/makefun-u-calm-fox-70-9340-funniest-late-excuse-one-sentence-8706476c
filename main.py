#!/usr/bin/env python3
"""Funniest Late Excuse: One Sentence, Judged.

Writes a single-sentence excuse for arriving late to a meeting to
/output/entry.txt. Deterministic: the same fixed text on every run,
standard library only, no network, no randomness, no clock.
"""

import os

EXCUSE = (
    "Sorry I'm late \u2014 my satnav rerouted me through a medieval "
    "reenactment and the knights held me hostage until I'd unhorsed "
    "one of them for the Wi-Fi password."
)


def main() -> None:
    if not 1 <= len(EXCUSE) <= 199:
        raise ValueError(f"excuse must be 1-199 chars, got {len(EXCUSE)}")
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(EXCUSE + "\n")


if __name__ == "__main__":
    main()
