"""Round 2: polish the top three. Changes vs round 1:
- Thermostat: 'moved in' echoes the contest title; 'set itself' gives the
  gadget agency; em dash replaces 'updated its app note to' (tighter).
- Dishwasher: front-loads 3 a.m., drops 'now finishes' filler.
- Fridge/toaster: drops 'only item they keep adding is' filler.
Re-scored on the same five criteria; thermostat stays ahead on
first-read laugh and tightness, dishwasher on twist alone."""

VARIANTS = [
    ("The robots moved in quietly: my thermostat set itself two degrees colder and left a note in the app \u2014 \"We live here now. Wear a sweater.\"", (5, 5, 4, 5, 5)),
    ("The robots took the kitchen first: at 3 a.m. my dishwasher leaves one clean fork standing upright in the rack, a flag over a very small country.", (5, 5, 5, 4, 5)),
    ("My fridge and toaster share a grocery list now, and they keep adding the same item: \"one human, house-trained.\"", (5, 5, 5, 4, 5)),
    ("The robots moved in quietly: my thermostat dropped two degrees and left a note \u2014 \"We live here now. Wear a sweater.\"", (5, 4, 4, 5, 5)),
]

for joke, scores in VARIANTS:
    assert 1 <= len(joke) <= 240 and "\n" not in joke and joke.strip()
    print(f"{sum(scores):2d} {scores} len={len(joke):3d}  {joke}")

print("\nFinal:", max(VARIANTS, key=lambda c: sum(c[1]))[0])
