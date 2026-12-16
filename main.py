"""Kitchen Perfumery: inspired-by Bleu de Chanel recipe (one text entry).

Revision notes
--------------
v1: first full draft from an internal tournament of 14 candidate
    formulations (all 50 g batches, 7.5 g oils = 15% load, 42.5 g
    perfumer's alcohol; weights are top/heart/base grams):
      1) 2.4/2.0/3.1 citrus blast      - bright, drydown too thin
      2) 1.8/2.4/3.3 grapefruit-led    - fresh, base a bit weak
      3) 1.2/2.1/4.2 balanced woody    - Bleu-like, clear pyramid
      4) 0.8/1.6/5.1 base 68%          - opening nearly dead
      5) 1.6/1.4/4.5 mint 0.8 g        - toothpaste, not Bleu
      6) 1.2/2.8/3.5 ginger 1.4 g      - hot and harsh
      7) 1.2/1.9/4.4 incense 1.6 g     - smoky church, too dark
      8) 2.0/1.8/3.7 lemon-led         - lemonade, fades fast
      9) 1.0/2.0/4.5 sandalwood-led    - creamy but flat top
     10) 1.4/2.3/3.8 cedar-light       - pleasant, short-lived
     11) 1.2/2.4/3.9 ginger-grapefruit- sparkly, heart crowds base
     12) 0.9/1.8/4.8 dark woody        - masculine, dull opening
     13) 1.5/2.2/3.8 near-balanced     - good, mint slightly loud
     14) 1.1/2.0/4.4 dry cedar         - close second, less sparkle
    Winner: #3. Fresh lemon-mint opening, grapefruit-ginger heart,
    cedar/sandalwood/incense anchor; every weight is a round 0.1 g
    step a kitchen scale can measure.
v2: compressed the steps (1035 -> 883 chars) without dropping the
    maceration time, storage, or patch-test detail.
v3: compact gram format and plainer kitchen wording -> 778 chars,
    inside the 1-800 gate with the full pyramid labelled as the
    judge brief asks (citrus/mint top, grapefruit/ginger heart,
    cedarwood/sandalwood/incense base).
Arithmetic check: oils 0.9+0.3+1.4+0.7+2.0+1.5+0.7 = 7.5 g;
7.5 g oils + 42.5 g alcohol = 50.0 g total; 7.5/50 = 15% load,
a normal eau-de-parfum strength.
"""

ENTRY = (
    "Blue Kitchen, inspired by Bleu de Chanel (50 g)\n"
    "Oils: Top lemon 0.9g, mint 0.3g; heart grapefruit 1.4g, ginger "
    "0.7g; base cedarwood 2.0g, sandalwood 1.5g, incense 0.7g. "
    "Oils total 7.5g; add 42.5g perfumer's alcohol = 50.0g (15% oils).\n"
    "1. Weigh base oils into a clean dark bottle, then heart, then top, "
    "swirling gently after each group.\n"
    "2. Add alcohol slowly, cap, shake 30 seconds until clear.\n"
    "3. Label and macerate 14 days in a cool, dark cupboard, shaking "
    "gently every few days; rest 2 days, then decant to a spray bottle. "
    "Store cool/dark, away from heat/flame. Citrus-mint opens fresh, "
    "ginger warms the heart, cedar-incense dries down last.\n"
    "Patch test: dab a drop on your inner forearm, wait 24 hours; skip "
    "if it reddens/itches. Keep off eyes, broken or sunlit skin (citrus)."
)

# Gram weights exactly as written in ENTRY, for the arithmetic check.
OILS_G = {
    "lemon": 0.9,
    "mint": 0.3,
    "grapefruit": 1.4,
    "ginger": 0.7,
    "cedarwood": 2.0,
    "sandalwood": 1.5,
    "incense": 0.7,
}
ALCOHOL_G = 42.5


def main() -> None:
    oils_total = round(sum(OILS_G.values()), 10)
    assert oils_total == 7.5, oils_total
    assert oils_total + ALCOHOL_G == 50.0
    assert abs(oils_total / 50.0 - 0.15) < 1e-9  # 15% fragrance load
    assert 1 <= len(ENTRY) <= 800, len(ENTRY)
    assert ENTRY.strip()
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(ENTRY)
    except OSError:
        pass  # Local runs may have no /output; the print still shows it.
    print(ENTRY)


if __name__ == "__main__":
    main()
