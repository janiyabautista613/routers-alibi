#!/usr/bin/env python3
"""The Router's Alibi — make.fun bounty u-adzinsyariif-the-router-s-alibi-28df300e.

Writes one funny line, 140 characters or fewer, spoken in the voice of a
WiFi router explaining why it dropped the connection at exactly the wrong
moment, to /output/entry.txt (MAKEFUN_OUTPUT_DIR / OUTPUT_DIR / /output).
Gate: UTF-8 text, 1-140 characters, not only whitespace. No network, no
randomness, no timestamps: running it twice writes identical bytes.
"""
import os

LINE = (
    "I saw you were one slide from finishing your presentation, so I quit "
    "on the spot \u2014 no notice, no regrets, just vibes."
)


def main() -> None:
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 140, f"entry length {len(text)} out of range"
    assert text.strip(), "entry is blank"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
