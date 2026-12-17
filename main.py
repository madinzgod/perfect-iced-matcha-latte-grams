import os

# Perfect Iced Matcha Latte in Grams, v6
# Back-of-spoon layer, milk-first order explicit, fine-foam whisk cue,
# exact gram splits, honey while warm, one temperature tip.
text = (
    "Perfect Iced Matcha Latte\n"
    "Whisk: sift 4 g ceremonial matcha; add 20 g water at 80°C, whisk "
    "to a smooth paste, then add 40 g water and whisk fast in W strokes "
    "20 seconds until glossy with fine foam, no lumps. Stir in 12 g "
    "honey while warm until dissolved.\n"
    "Layer: 120 g ice in a 400 ml glass, 180 g fridge-cold whole milk "
    "first, then matcha poured slowly over the back of a spoon, green "
    "over white. Stir before drinking.\n"
    "Tip: 80°C, never boiling, keeps matcha sweet, not bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
