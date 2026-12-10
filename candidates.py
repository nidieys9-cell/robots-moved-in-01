"""Round 1 candidates, scored against the judge's five criteria (1-5 each):
1 on-theme robots/everyday life, 2 specific routine/gadget,
3 fresh specific twist, 4 one-line first-read laugh, 5 tight wording."""

CANDIDATES = [
    # (joke, scores)
    ("The robots took over quietly: my thermostat dropped two degrees and updated its app note to \"We live here now. Wear a sweater.\"", (5, 5, 4, 5, 5)),
    ("The robots took the kitchen first: my dishwasher now finishes at 3 a.m. and leaves one clean fork standing upright, like a flag over a very small country.", (5, 5, 5, 4, 4)),
    ("My smart lock still lets me in, but only after a pause long enough to remind me whose house it is now.", (4, 5, 4, 5, 5)),
    ("My fridge and toaster now share a grocery list, and the only item they keep adding is \"one human, house-trained.\"", (5, 5, 5, 4, 4)),
    ("My coffee maker learned my schedule, then started making one cup less each Monday until I apologized to it out loud.", (4, 5, 4, 4, 4)),
    ("The robot vacuum has mapped every room and now parks facing my bedroom door each night, like it's waiting for a surrender.", (5, 5, 3, 4, 4)),
    ("My electric toothbrush buzzes twice when I miss a spot and once when the other appliances are talking about me.", (4, 5, 4, 4, 5)),
    ("The washing machine stole one sock from every load until it had enough for a tiny flag, then declared the laundry room independent.", (4, 5, 3, 4, 4)),
]

for joke, scores in CANDIDATES:
    assert 1 <= len(joke) <= 240, len(joke)
    assert "\n" not in joke and joke.strip()
    print(f"{sum(scores):2d} {scores} len={len(joke):3d}  {joke}")

best = max(CANDIDATES, key=lambda c: sum(c[1]))
print("\nRound 1 leader:", best[0])
