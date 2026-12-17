import os

# Perfect Iced Matcha Latte in Grams, v8
# Serves, sift rationale, sugar swap grams, milk swap effect,
# two-stage whisk, big-ice dilution control, temperature tip.
text = (
    "Perfect Iced Matcha Latte (4:60:180, serves 1)\n"
    "Sift 4 g ceremonial matcha (unsifted = lumps). Whisk with 20 g "
    "water at 80°C to a paste, add 40 g, whisk W-strokes 20 seconds "
    "till glossy, fine foam. Stir 12 g honey in warm, or 10 g sugar.\n"
    "Chill 400 ml glass; 120 g big ice, 180 g cold whole milk (oat: "
    "sweeter, thinner). Pour matcha over a spoon's back: sharp "
    "green-over-white. Stir 3 turns, sip.\n"
    "Tip: 80°C, never boiling—sweet, vivid, not bitter. Big ice melts "
    "slow; last sip balanced, never watery."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
