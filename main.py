"""Rose-Forward Coco Veil - DIY Coco Mademoiselle copycat recipe entry."""

import os

HEADER = [
    "Rose-Forward Coco Veil - 10 ml EDP (1 drop = 0.05 ml)",
    "Top:Heart:Base = 30:40:30 (12:16:12 drops).",
]

# Fragrance pyramid: citrus sparkle, floral heart, warm musky dry-down.
PYRAMID = [
    "Top: bergamot EO (bergapten-free) 7 drops (0.35 ml), sweet orange EO 5 (0.25 ml).",
    "Heart: rose fragrance oil 9 (0.45 ml), jasmine fragrance oil 7 (0.35 ml).",
    "Base: patchouli EO 4 (0.20 ml), vanilla fragrance oil 4 (0.20 ml), white musk fragrance oil 4 (0.20 ml).",
]

METHOD = [
    "Add 7.4 ml perfumer's alcohol (or 95% vodka), 0.4 ml distilled water, 0.2 ml glycerin. Cap amber bottle, swirl; macerate 3 weeks cool/dark, shake weekly; coffee-filter into 10 ml atomizer.",
    "Spray: shake, mist 1-2 sprays from 15 cm onto pulse points or clothing.",
    "Safety: patch test 24 h; never apply undiluted; avoid eyes; bergamot may photosensitize - keep treated skin out of sun 12 h.",
]

SECTIONS = (HEADER, PYRAMID, METHOD)


def build_entry():
    lines = []
    for section in SECTIONS:
        lines.extend(section)
    return "\n".join(lines)


def main():
    text = build_entry()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    try:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(text)
    except OSError:
        pass
    print(text)


if __name__ == "__main__":
    main()
