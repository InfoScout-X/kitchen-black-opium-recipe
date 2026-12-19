"""Kitchen Perfumery: An Inspired-By Black Opium Recipe

Gate: /output/entry.txt, UTF-8, 1-1000 characters.
Revised: 30 g batch, IFRA check and patch test kept explicit.
"""

import os

ENTRY = (
    "Black Opium-inspired, 30 g batch (~15% fragrance). Weigh (0.01 g "
    "scale): coffee absolute 0.60 g, vanilla absolute 0.90 g, jasmine "
    "absolute 0.60 g, orange blossom absolute 0.50 g, pear accord "
    "0.50 g, pink pepper oil 0.20 g, patchouli oil 0.70 g, cedarwood "
    "oil 0.50 g; perfumer's alcohol 25.50 g.\n"
    "Steps: 1) Warm thick absolutes in closed vials in lukewarm water. "
    "2) Add all scent materials to a clean amber glass bottle; swirl. "
    "3) Add alcohol in 3 portions, swirling after each; cap and shake "
    "1 minute. 4) Label with date/ingredients.\n"
    "Macerate 14 days in a cool dark cupboard, shaking daily, then "
    "cure 7 more days undisturbed; optional chill 24 h and "
    "coffee-filter into a spray bottle.\n"
    "Safety: check each supplier's IFRA skin limit and reduce any "
    "material above it (top up with alcohol). Patch-test one spray "
    "inside the elbow; wait 24 h. Stop if redness/itching; avoid "
    "eyes, broken/irritated skin and flames. For personal use only."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 1000
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()

# Design notes — inspired-by Black Opium, kitchen scale.
# The formula is built only from the publicly known notes:
# coffee and vanilla carry the gourmand heart, jasmine and
# orange blossom supply the white flowers, pear and pink
# pepper open it bright, and patchouli with cedarwood anchors
# the drydown. Scent materials total 4.50 g in 25.50 g of
# perfumer's alcohol, a 30 g batch at about 15% fragrance,
# strong enough to read as perfume without wasting absolutes.
# Every amount is weighable on a 0.01 g scale, the steps need
# only an amber bottle and lukewarm water, and the safety
# block tells a beginner to respect supplier IFRA limits and
# patch-test before wearing it.
