"""Kitchen candle recipe written to /output/entry.txt.

Entry for the make.fun bounty "Kitchen Candle: An Inspired-by
Mahogany Teakwood Recipe"
(u-jackxyz72-kitchen-candle-an-inspired-by-mahogany-acf1684a).

The program writes one original inspired-by recipe to
/output/entry.txt: UTF-8 text inside the 1-1000 character gate.
It is fully deterministic: every run writes the same bytes.

Amounts, checked in code below: 170g soy wax + 17g fragrance
(10% of the wax weight) = 187g total. The fragrance split by
public note -- 7g rich mahogany, 5g black teakwood, 3g dark oak,
2g frosted lavender -- sums to exactly the 17g fragrance load.
"""

import os

WAX_G = 170
FRAGRANCE_G = 17
NOTE_G = {
    "rich mahogany": 7,
    "black teakwood": 5,
    "dark oak": 3,
    "frosted lavender": 2,
}

ENTRY = """Mahogany Teakwood-Inspired Kitchen Candle (original blend, not the proprietary formula)
Makes one 187g candle in a 220ml, 70mm-wide heatproof jar.
Weigh: 170g soy container wax + 17g fragrance (10% of the wax weight): 7g rich mahogany, 5g black teakwood, 3g dark oak and 2g frosted lavender fragrance oils. 170+17=187g total.
Wick: one CD-18 cotton wick for the 70mm jar, stuck centred to the base and held straight.
1. Melt the wax in a double boiler to 75°C (167°F) on a thermometer, never over direct heat.
2. Cool to 60°C (140°F), add all 17g fragrance and stir slowly for 2 minutes, so the frosted lavender lifts the deep mahogany, teakwood and oak.
3. At 55°C (131°F), pour slowly down the jar's side, tap gently to release bubbles and re-centre the wick.
4. Cool undisturbed 24 hours, then lid and cure 10-14 days in a cool, dark place before the first burn.
Safety: trim the wick to 5mm before every burn, and never leave the lit candle unattended or near anything flammable."""


def main() -> None:
    # Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry is {len(ENTRY)} chars, gate is 1-1000")
    if not ENTRY.strip():
        raise ValueError("entry must not be only whitespace")
    ENTRY.encode("utf-8")

    # Arithmetic: the fragrance split sums to the load, the load is
    # 10% of the wax weight, and wax + fragrance is the stated total.
    if sum(NOTE_G.values()) != FRAGRANCE_G:
        raise ValueError("note grams do not sum to the fragrance load")
    if FRAGRANCE_G * 10 != WAX_G:
        raise ValueError("fragrance load is not 10% of the wax weight")
    if WAX_G + FRAGRANCE_G != 187:
        raise ValueError("wax + fragrance is not the 187g total")

    # Brief beats: every public note with its gram amount, the wax
    # amount, the fragrance load, the wick size, melt/mix/pour
    # steps, the curing time and the burn-safety note.
    markers = (
        "original blend, not the proprietary formula",
        "170g soy container wax",
        "17g fragrance (10% of the wax weight)",
        "7g rich mahogany",
        "5g black teakwood",
        "3g dark oak",
        "2g frosted lavender",
        "CD-18 cotton wick",
        "70mm",
        "Melt the wax in a double boiler to 75°C (167°F)",
        "Cool to 60°C (140°F), add all 17g fragrance",
        "stir slowly for 2 minutes",
        "At 55°C (131°F), pour slowly",
        "cure 10-14 days",
        "Safety: trim the wick to 5mm",
        "never leave the lit candle unattended",
    )
    for marker in markers:
        if marker not in ENTRY:
            raise ValueError(f"entry is missing its {marker!r} beat")

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # The grader reads /output as another user, so the file must be
    # world-readable whatever umask the sandbox starts with.
    os.chmod("/output/entry.txt", 0o644)
    with open("/output/entry.txt", "rb") as f:
        if f.read().decode("utf-8") != ENTRY:
            raise ValueError("written entry does not match the recipe")


if __name__ == "__main__":
    main()
