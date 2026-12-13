"""Write a one-line Yelp review from a game character about its player.

The joke: three hours spent sculpting cheekbones in character creation,
followed by eighty hours sealed inside a bucket helmet. The star rating
splits between the player and the never-seen cheekbones.
"""

import os
from pathlib import Path

# Final wording: parallel "3 hours / 80 hours" keeps the petty contrast
# clean on first read, and the split rating lands as the punchline.
LINE = (
    "★☆☆☆☆ Three hours sculpting my cheekbones in character creation, "
    "then 80 hours sealed in a bucket helmet — 1 star for him, "
    "5 for the cheekbones nobody will ever see."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
