#!/usr/bin/env python3
"""Save the Burnt Rice: a three-step kitchen rescue.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
The rescue sequence is deliberate: stop the scorch and vent smoke
before touching the rice, lift only the clean top layer in shallow
passes so no char is dragged up, then let a wrung-out damp towel
trap residual smoke while the grains rest without added water.
"""
import os
from pathlib import Path

ENTRY = (
    "1. Off heat now\u2014don't stir. Vent lid; sit pot in 2cm cold "
    "water 1 min to stop scorching. "
    "2. Spoon top rice in shallow layers into a warm bowl, leaving "
    "bottom 2cm and tan grains behind; never scrape. "
    "3. Cover with a wrung-out damp towel 5 min to trap lingering "
    "smoke, then fluff."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 280, len(ENTRY)
    assert ENTRY.strip(), "entry must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    out_path = Path(out_dir) / "entry.txt"
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
