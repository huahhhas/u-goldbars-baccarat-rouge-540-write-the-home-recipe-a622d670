import os

RECIPE = """Baccarat Rouge 540 — Home Inspired Blend (20% EDP, 10 ml)

Concentrate (50 drops): saffron infusion 6, jasmine absolute 6, amberwood 8, ambergris accord 6, fir balsam 5, cedarwood 6, sugar cane accord 4, ambroxan 5, oakmoss absolute 4. (50 drops = 2.5 ml.)

1. Add base notes first (fir balsam, cedarwood, sugar cane, ambroxan, oakmoss), then heart (amberwood, ambergris), then top (saffron, jasmine). Stir gently.
2. Add 7.5 ml perfumer's alcohol, cap, shake 30 seconds.
3. Macerate 4-6 weeks in a cool, dark place; shake weekly.
4. Filter if cloudy; bottle in amber glass.

Buy from perfumery suppliers or aromatherapy shops; use food-grade saffron (steep 10 threads in 5 ml alcohol for a week) and pre-diluted absolutes if available.

Skin test: dab one drop on the inner wrist, wait 24 hours. Apply 1-2 sprays to pulse points only. Store upright, away from heat and light; use within 12 months. Settled when the alcohol smell fades and the warm amber-sugar drydown lasts 6+ hours."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
