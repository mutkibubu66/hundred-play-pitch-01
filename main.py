#!/usr/bin/env python3
"""Pigeon Post - a four-line game pitch for The Hundred-Play Pitch Jam.

Writes the pitch to /output/entry.txt (the grader's path), falling back
to ./output/entry.txt when /output is not writable locally.
"""

import os
from pathlib import Path

PITCH = """Name: Pigeon Post
Hook: You are the city's only pigeon postman, and the whole city rearranged itself overnight.
Core loop: In the first 30 seconds you snatch the day's one letter, read its three-word clue, flap over the rooftops, dodge laundry lines and one very grumpy hawk, and drop the letter down the right chimney before the ink dries.
Why replay: Every dawn the city shuffles its streets, windows and winds; one hundred hand-written letters each hide a secret address, your pigeon learns one new trick per delivery, and the hundredth letter is addressed to you, so no two mornings ever fly alike."""

WORDS = len(PITCH.split())


def main() -> None:
    text = PITCH.strip() + "\n"
    assert 1 <= len(text) <= 800, f"pitch is {len(text)} chars, must be 1-800"
    assert WORDS <= 120, f"pitch is {WORDS} words, must be <= 120"
    assert len(text.strip().splitlines()) == 4, "pitch must be exactly four lines"

    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    try:
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text, encoding="utf-8")
    except OSError:
        out_dir = Path("output")
        out_dir.mkdir(parents=True, exist_ok=True)
        out_path = out_dir / "entry.txt"
        out_path.write_text(text, encoding="utf-8")

    print(f"wrote {out_path} ({len(text)} chars, {WORDS} words, 4 lines)")


if __name__ == "__main__":
    main()
