#!/usr/bin/env python3
"""One Line Only: Your Cat's Honest Review of You.

Writes a single line (1-120 chars) to /output/entry.txt: the honest
review a cat would give its human. Review-format framing gives the
cat's verdict a setup (heated laptop, prompt room service) and a
twist (the staff locks the bathroom door right at peak zoomies).
"""

import os

ENTRY = (
    "Four stars: heated laptop, prompt room service, "
    "but staff bolts the bathroom door the second my 3 a.m. zoomies peak."
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 120, f"entry is {len(text)} chars, must be 1-120"
    assert "\n" not in text, "entry must be a single line"
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
