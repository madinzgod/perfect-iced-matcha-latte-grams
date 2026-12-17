import os

# Perfect Iced Matcha Latte in Grams, v9
# Ratio headline, sift, two-stage whisk, salt cue, oat adjustment,
# spoon-back layer, bitter/weak/watery fixes, dilution control.
text = (
    "Perfect Iced Matcha Latte 4:12:60:180g, serves 1\n"
    "Sift 4g ceremonial matcha (unsifted=lumps); whisk 20g 80°C water "
    "to paste, +40g, W-whisk 20s to glossy microfoam. Stir 12g honey "
    "(or 10g sugar)+0.2g salt warm.\n"
    "120g big ice, chilled 400ml glass, 180g cold whole milk "
    "(oat: honey 10g). Float matcha over spoon back—sharp green layer. "
    "Stir 3 turns, sip.\n"
    "Fix: bitter→75°C water; weak→5g matcha/50g water; watery→160g "
    "milk, more ice. 80°C=vivid-sweet, never bitter; big ice melts "
    "slow, last sip balanced."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
