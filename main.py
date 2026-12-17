import os
from pathlib import Path

TEXT = """Velvet Vanilla Espresso Simmer
Mix 600 ml water, 18 g whole coffee beans lightly cracked, 1/2 vanilla pod split and scraped, 8 g vanilla sugar, 4 g cocoa nibs, 6 g toasted coconut flakes, 2 g dried orange peel, 2 cracked cardamom pods and 1 g black tea in a small saucepan.
1. Heat to 85°C, not boiling.
2. Cover 10 minutes; uncover and hold at the lowest simmer 20 minutes, adding 100 ml hot water if needed.
3. Move pan to a heatproof mat in the room; refresh with 200 ml hot water for a second hour.
Scent: orange-cardamom lift, soft espresso crema, then vanilla-bean custard with toasted coconut and cocoa—warm, polished, neither note shouts. Room scent only—never apply to skin."""

# Balance notes: 18 g coffee gives a clear espresso base without bitterness;
# only 2 cardamom pods keep the spice as a bright lift rather than a curry
# note; 1 g black tea adds dry tannic structure so the vanilla, coconut and
# cocoa read as polished custard instead of flat sweetness.
assert len(TEXT) <= 800, f"entry text is {len(TEXT)} chars, limit is 800"


def write_entry(output_path: Path) -> None:
    """Write the recipe text (plus a trailing newline) to the output path."""
    if output_path.parent != Path("."):
        output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(TEXT + "\n", encoding="utf-8")


def main() -> None:
    write_entry(Path(os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")))


if __name__ == "__main__":
    main()
