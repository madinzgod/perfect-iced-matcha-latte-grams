import os

# Perfect Iced Matcha Latte in Grams, v3
# Numbered two-step build: paste-then-foam whisk with exact gram splits,
# honey in while warm, clean spoon-layered pour over whole milk and ice.
text = (
    "Perfect Iced Matcha Latte\n"
    "1) Sift 4 g ceremonial matcha. Add 20 g water at 80°C; whisk to "
    "a smooth paste. Add 40 g more 80°C water; whisk fast in W strokes "
    "20 seconds until glossy, fine foam, no lumps. Stir in 12 g honey "
    "while warm until dissolved.\n"
    "2) Put 120 g ice in a 400 ml glass, add 180 g cold whole milk, "
    "then pour matcha slowly over a spoon for clean green-over-white "
    "layers. Stir before drinking.\n"
    "Tip: 80°C, not boiling, keeps ceremonial matcha sweet instead "
    "of bitter."
)

assert 1 <= len(text) <= 500, len(text)
assert text.strip()

out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(text)
