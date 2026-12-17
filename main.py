import os

# Perfect Iced Matcha Latte in Grams, v2
# Two-stage whisk: sift, paste with a third of the water, then foam;
# honey dissolves while warm; matcha layered over milk and ice.
text = (
    "Perfect Iced Matcha Latte\n"
    "Sift 4 g ceremonial matcha; add 20 g water at 80°C, whisk to a "
    "smooth paste, then add 40 g water and whisk in fast W strokes "
    "20 seconds until glossy, foamy and lump-free. Stir in 12 g honey while warm.\n"
    "In a 400 ml glass put 120 g ice and 180 g cold milk; pour the "
    "matcha slowly over a spoon to layer green over white. "
    "Stir before drinking.\n"
    "Tip: 80°C, never boiling, keeps matcha sweet, not bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
