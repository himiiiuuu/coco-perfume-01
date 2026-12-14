import os

RECIPE = (
    "COCO-INSPIRED, BUILT UPSIDE DOWN (10 ml spray)\n"
    "Need: 10 ml spray bottle, 8 ml perfumer's alcohol (or 96% ethanol), "
    "pipette, and the oils below.\n"
    "1. Base first, into the bottle: white musk 5 drops, patchouli 4, vanilla "
    "4, vetiver 2. Swirl 10 seconds - this warm, earthy floor lingers longest.\n"
    "2. Heart: May rose 5 drops, jasmine 4, lychee 3. Lychee is my bridge - "
    "its juicy sweetness stitches flowers to citrus.\n"
    "3. Top last, so it stays bright: Sicilian orange 6 drops, bergamot 5. "
    "Add alcohol, cap, shake gently 30 seconds.\n"
    "4. Rest in a dark drawer overnight (48 hours if patient), shake once. "
    "Patch-test, then spray pulse points; use FCF bergamot for sunny days. "
    "Citrus sparkles, rose-jasmine-lychee blooms, patchouli-vetiver-vanilla-"
    "musk settles - a fresh feminine chypre mixed in ten minutes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE + "\n")
    print(RECIPE)
    print(len(RECIPE), "characters")


if __name__ == "__main__":
    main()
