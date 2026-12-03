import os

# One-pan student breakfast: crisp toast rounds are the dippers for yolk and yogurt.

TEXT = """Dippy Egg-in-a-Hole Cheese Toast, Garlic Yogurt Dip — 7 minutes, ~44g protein, one pan.
Ingredients: 2 slices bread; 2 eggs; 40g grated cheddar; 150g Greek yogurt; 10g butter; 1/2 tsp garlic powder; 1 spring onion, sliced; hot sauce; salt; black pepper.
1. Stir yogurt, garlic powder, half the spring onion and a pinch of salt in a small bowl. Cut a round hole in each bread slice with a glass; keep the rounds.
2. Melt butter in one pan on medium. Lay in the bread and rounds; crack an egg into each hole. Season, scatter cheddar over the bread (not the yolks).
3. Cover 2-3 minutes until whites are set, yolks still runny and undersides crisp and golden.
4. Serve with the cool yogurt dip, remaining spring onion and hot sauce. Dip the crisp rounds in yolk, then yogurt.
Protein: eggs 12g + cheddar 10g + yogurt 15g + bread 7g = ~44g."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
