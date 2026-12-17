import os

# Perfect Iced Matcha Latte in Grams, v5
# Final-strength: exact gram splits, paste-then-foam whisk, honey while
# warm, fridge-cold milk, spoon layer, taste cue, one temperature tip.
text = (
    "Perfect Iced Matcha Latte\n"
    "Whisk: sift 4 g ceremonial matcha; add 20 g water at 80°C, whisk "
    "to a smooth paste, then add 40 g water and whisk fast in W strokes "
    "20 seconds until glossy, fine foam, no lumps. Stir in 12 g honey "
    "while warm until dissolved.\n"
    "Layer: 120 g ice in a 400 ml glass, 180 g fridge-cold whole milk, "
    "then pour matcha slowly over a spoon, green over white. Stir "
    "before drinking: vivid, creamy, gently sweet.\n"
    "Tip: 80°C, never boiling, keeps matcha sweet, not bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
