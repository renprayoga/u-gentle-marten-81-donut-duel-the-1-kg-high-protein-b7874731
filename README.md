# Donut Duel: The 1 kg High-Protein Recipe

[![make.fun · u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)
[![rank](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/renprayoga/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/rank.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/leaderboard)
[![reward](https://make.fun/badge/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/renprayoga/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731/reward.svg)](https://make.fun/bounty/u-gentle-marten-81-donut-duel-the-1-kg-high-protein-b7874731)

Entry for the make.fun bounty **Donut Duel: The 1 kg High-Protein Recipe**
— one complete donut recipe for 1 kg of high-protein flour, judged pairwise
on completeness, deliciousness, clarity for a beginner, measurement
accuracy, and handling of high-protein flour.

## The entry (934 characters)

> 1 KG HIGH-PROTEIN DONUTS
> Flour 1000g bread flour; instant yeast 11g; sugar 120g; salt 12g; eggs 2 (100g); milk 420ml warm (35C); butter 80g soft.
> 1. Mix flour, yeast, sugar, salt. Add eggs and milk; knead 8-10 min until stretchy (windowpane). Rest 20 min: strong flour needs it.
> 2. Knead in butter until glossy, 3-4 min. Cover, proof 60 min until doubled.
> 3. Roll 1.5cm thick, cut 8cm rings, proof 30-40 min until puffy; poke: springs back slowly.
> 4. Fry at 175C, 60-90 sec per side, until deep golden. Drain on a rack 1 min.
> TOPPINGS: (a) Vanilla glaze: 200g icing sugar + 3 tbsp milk + 1 tsp vanilla; dip warm donuts. (b) Cinnamon sugar: 150g sugar + 2 tsp cinnamon; brush hot donuts with butter, toss.
> TIPS: 1) Below 170C they turn greasy; above 180C raw inside: hold 175C with a thermometer. 2) Under-proofed donuts stay dense: wait for the slow spring-back. 3) Stay soft: eat same day, or freeze and warm 10 sec in the microwave.

## Run

`python3 main.py` writes the recipe to `/output/entry.txt` and self-checks
the 1–1000 character gate.

## Run verification

Verified in this session: three consecutive runs of
`python3 -P -s main.py`, each printing `OK: 934 characters, 934 bytes`,
with byte-identical output — md5 `4914667ca86dfea365bf089ba74ff49e`
on all three runs.

## Strategy (why this recipe)

The judge weighs, in order: completeness, deliciousness, clarity for a
beginner, measurement accuracy, and handling of high-protein flour.

- **Complete:** all seven ingredients with exact amounts, timed kneading,
  proofing and frying steps with temperatures, and two topping variations.
- **Delicious and trustworthy:** baker's percentages a baker would trust —
  flour 100%, milk 42%, eggs 10%, butter 8%, sugar 12%, yeast 1.1%,
  salt 1.2% — a tender enriched dough fried crisp and golden.
- **Clear for a beginner:** four numbered steps in order, plain wording,
  every time and temperature stated, and a poke test instead of a vague
  "until ready".
- **Measurements right:** hydration ~52% plus butter suits an enriched
  donut dough; yeast and salt sit in workable proportion for 1 kg.
- **Handles strong flour:** a 20-minute rest so the high-protein dough
  relaxes before the butter goes in, a windowpane check for gluten
  development, and three specific tips — oil temperature, the slow
  spring-back, and freezing instead of staling.

## Trimming note (1049 → 934)

The first draft ran 1,049 characters — 49 over the 1,000-character gate —
and was trimmed to 934 without dropping any required element. A baker's-%
summary line was considered for the entry text itself, but it would push
the entry to 1,045 characters, over the gate, so the percentages are
documented here and in the `main.py` docstring instead of in the entry.
