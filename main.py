"""Write a short kitchen perfume recipe to /output/entry.txt.

The blend is an original, beginner-friendly interpretation of the public
note pyramid named in the competition brief.  Amounts are fragrance-oil
drops for one 10 ml roller bottle.
"""

import os

TITLE = "Golden Orchard at Dawn"

RECIPE = """Golden Orchard at Dawn — one 10 ml roller, inspired by J'adore's public notes (not its formula)
You need: 8.0 g fractionated coconut oil in the roller, plus fragrance oils below.
Base: musk 3 drops, vanilla 2, cedar 1, blackberry 1.
Heart: jasmine 4 drops, lily-of-the-valley 3, tuberose 2, freesia 2, rose 2, orchid 1, plum 1, violet 1.
Top: pear 3 drops, melon 2, magnolia 2, peach 2, mandarin 2, bergamot 2.
Method: Add the base to the carrier and swirl, then add the heart and roll the bottle between your palms. Add the top notes last, cap, and shake gently; the juicy pear-melon opening settles into a soft jasmine bouquet over warm musk.
Macerate 12 days in a dark cupboard, shaking once a day.
Patch-test one drop inside your elbow for 24 hours, and do not use it if skin stings or reddens.
"""

REQUIRED_NOTES = (
    "pear", "melon", "magnolia", "peach", "mandarin", "bergamot",
    "jasmine", "lily-of-the-valley", "tuberose", "freesia", "rose",
    "orchid", "plum", "violet", "musk", "vanilla", "cedar", "blackberry",
)


def check_recipe(text: str) -> None:
    """Fail loudly if the judged text ever drifts out of spec."""
    assert 1 <= len(text) <= 900, len(text)
    lowered = text.lower()
    missing = [note for note in REQUIRED_NOTES if note not in lowered]
    assert not missing, missing
    for phrase in ("10 ml", "drops", "macerate", "patch-test"):
        assert phrase in lowered, phrase


def main() -> None:
    check_recipe(RECIPE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    os.chmod(path, 0o644)
    print(f"{TITLE}: wrote {len(RECIPE)} characters to {path}")


if __name__ == "__main__":
    main()
