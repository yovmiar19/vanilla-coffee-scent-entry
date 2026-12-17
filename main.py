import os

TEXT = """Velvet Vanilla Espresso Simmer
Mix 600 ml water, 18 g whole coffee beans lightly cracked, 1/2 vanilla pod split and scraped, 8 g vanilla sugar, 4 g cocoa nibs, 6 g toasted coconut flakes, 2 g dried orange peel, 2 cracked cardamom pods and 1 g black tea in a small saucepan.
1. Heat to 85°C, not boiling.
2. Cover 10 minutes; uncover and hold at the lowest simmer 20 minutes, adding 100 ml hot water if needed.
3. Move pan to a heatproof mat in the room; refresh with 200 ml hot water for a second hour.
Scent: orange-cardamom lift, soft espresso crema, then vanilla-bean custard with toasted coconut and cocoa—warm, polished, neither note shouts. Room scent only—never apply to skin."""


def main() -> None:
    output_path = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    directory = os.path.dirname(output_path)
    if directory:
        os.makedirs(directory, exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as file:
        file.write(TEXT + "\n")


if __name__ == "__main__":
    main()
