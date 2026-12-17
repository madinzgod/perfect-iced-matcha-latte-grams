import os

# Perfect Iced Matcha Latte in Grams, v7
# Ratio headline, two-stage whisk, big-ice dilution control, chilled
# glass, sharp layer cue, measured stir, temperature tip with payoff.
text = (
    "Perfect Iced Matcha Latte (4:60:180)\n"
    "Sift 4 g ceremonial matcha. Add 20 g water at 80°C; whisk to a "
    "paste. Add 40 g more; whisk W-strokes 20 seconds to glossy fine "
    "foam, zero lumps. Stir in 12 g honey while warm.\n"
    "Chill a 400 ml glass. Add 120 g big ice, then 180 g cold whole "
    "milk. Pour matcha slowly over a spoon's back: sharp "
    "green-over-white layers. Stir 3 turns, then sip.\n"
    "Tip: 80°C, never boiling, keeps it sweet and vivid, not bitter; "
    "big ice melts slow, last sip stays balanced."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
