import os

ENTRY = (
    "Beginner Black Opium-inspired kitchen perfume, 30 g (15% scent). Weigh on a 0.01 g scale into a glass spray bottle: "
    "perfumer's alcohol 25.50 g; coffee CO2 extract 0.90 g; vanillin 0.30 g; jasmine absolute 0.45 g; "
    "orange blossom absolute 0.45 g; pear accord fragrance oil 0.60 g; pink pepper CO2 0.15 g; "
    "patchouli oil 0.60 g; Atlas cedarwood oil 1.05 g. Scent total 4.50 g. "
    "1) Stand the alcohol in lukewarm water, add the vanillin, and swirl until dissolved. "
    "2) Add cedar, patchouli and coffee; shake 30 seconds. "
    "3) Add jasmine, orange blossom, pear and pink pepper; shake again. Seal and label with date and ingredients. "
    "Macerate 3 weeks in a cool dark cupboard, shaking gently every few days, then cure 1 week before use. "
    "If cloudy, chill overnight and pass once through a coffee filter. "
    "Patch test: one spray on the inner forearm, wait 24 hours; do not use if red or itchy. "
    "Flammable: keep from flame, eyes, broken skin and children; never ingest."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
