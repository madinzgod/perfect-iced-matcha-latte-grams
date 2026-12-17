import os

# Perfect Iced Matcha Latte in Grams, v1
# One glass, all in grams: ceremonial matcha whisked smooth, sweetened
# while warm, then layered over cold milk and ice.
text = (
    "Perfect Iced Matcha Latte (1 glass)\n"
    "4 g ceremonial matcha, 60 g water, 180 g cold milk, "
    "12 g honey, 120 g ice.\n"
    "Whisk the matcha with the water at 80°C in fast M-shaped strokes "
    "for 30 seconds, until smooth and lightly frothy; stir in the honey "
    "until it dissolves. Fill a tall glass with the ice, pour in the "
    "milk, then slowly pour the "
    "matcha over the ice so it layers green over white. "
    "Stir before drinking.\n"
    "Tip: keep the water at 80°C - hotter water makes matcha bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
