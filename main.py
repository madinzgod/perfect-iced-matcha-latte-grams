import os

# Perfect Iced Matcha Latte in Grams, v4
# Same precision, tighter: labeled Whisk/Layer halves, every gram split
# explicit, one temperature tip, nothing extra.
text = (
    "Perfect Iced Matcha Latte\n"
    "Whisk: sift 4 g ceremonial matcha, add 20 g water at 80°C to a "
    "smooth paste, then 40 g more water; whisk fast in W strokes "
    "20 seconds until glossy, fine foam, no lumps. Stir in 12 g honey "
    "while warm until dissolved.\n"
    "Layer: 120 g ice in a 400 ml glass, 180 g cold whole milk, then "
    "matcha poured slowly over a spoon, green over white. Stir before "
    "drinking.\n"
    "Tip: 80°C, never boiling, keeps matcha sweet, not bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
