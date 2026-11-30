"""Donut Duel: The 1 kg High-Protein Recipe.

Writes one complete donut recipe for 1 kg of high-protein (bread) flour
to /output/entry.txt and self-validates the program gate (1-1000 UTF-8
characters, not whitespace-only).

Strategy
--------
1. Complete: exact amounts for 1 kg flour, timed steps, TWO toppings
   (vanilla glaze + cinnamon sugar).
2. Delicious and believable: baker's percentages that hold up for a
   strong flour dough - milk 42%, eggs 10%, butter 8%, sugar 12%,
   instant yeast 1.1%, salt 1.2% - fried at 175C so the crumb is soft,
   risen and crisp, never greasy.
3. Clear for beginners: numbered steps in order, plain language, every
   time and temperature stated.
4. High-protein flour handled explicitly: a 20-minute rest after the
   first knead so the strong gluten relaxes, the windowpane test, and
   the slow spring-back poke test for proofing - plus three specific
   tips (temperature control, under-proofing, keeping them soft).
5. Small is better: the entry is 934 characters, trimmed from a
   1049-character draft without dropping any required element, because
   the tie-break rewards fewer bytes. (A baker's-% summary line was
   considered for the entry itself but would push it to 1045
   characters, over the 1000 gate, so the percentages live here and in
   the README instead.)

Verification: run this file three times and compare md5 of
/output/entry.txt - output is deterministic (934 characters, 934 bytes).
Verified in this session: three consecutive runs, md5
4914667ca86dfea365bf089ba74ff49e every time.
"""

import os
import sys

ENTRY = (
    "1 KG HIGH-PROTEIN DONUTS\n"
    "Flour 1000g bread flour; instant yeast 11g; sugar 120g; salt 12g; "
    "eggs 2 (100g); milk 420ml warm (35C); butter 80g soft.\n"
    "1. Mix flour, yeast, sugar, salt. Add eggs and milk; knead 8-10 min "
    "until stretchy (windowpane). Rest 20 min: strong flour needs it.\n"
    "2. Knead in butter until glossy, 3-4 min. Cover, proof 60 min until "
    "doubled.\n"
    "3. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy; "
    "poke: springs back slowly.\n"
    "4. Fry at 175C, 60-90 sec per side, until deep golden. Drain on a "
    "rack 1 min.\n"
    "TOPPINGS: (a) Vanilla glaze: 200g icing sugar + 3 tbsp milk + 1 tsp "
    "vanilla; dip warm donuts. (b) Cinnamon sugar: 150g sugar + 2 tsp "
    "cinnamon; brush hot donuts with butter, toss.\n"
    "TIPS: 1) Below 170C they turn greasy; above 180C raw inside: hold "
    "175C with a thermometer. 2) Under-proofed donuts stay dense: wait "
    "for the slow spring-back. 3) Stay soft: eat same day, or freeze and "
    "warm 10 sec in the microwave."
)


def main() -> int:
    out_path = "/output/entry.txt"
    os.makedirs("/output", exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY)

    with open(out_path, "r", encoding="utf-8") as fh:
        written = fh.read()

    chars = len(written)
    nbytes = len(written.encode("utf-8"))
    if written != ENTRY:
        print("FAIL: written content differs from ENTRY", file=sys.stderr)
        return 1
    if not (1 <= chars <= 1000):
        print(f"FAIL: {chars} characters, outside 1-1000", file=sys.stderr)
        return 1
    if not written.strip():
        print("FAIL: entry is whitespace only", file=sys.stderr)
        return 1
    print(f"OK: {chars} characters, {nbytes} bytes -> {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
