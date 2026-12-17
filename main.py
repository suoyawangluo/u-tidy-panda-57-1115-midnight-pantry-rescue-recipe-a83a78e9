import os

ENTRY = """MIDNIGHT PANTRY PASTA AL TONNO (1 hungry cook, 12 minutes)
Ingredients: 100g spaghetti; 1 x 145g tin tuna in oil; 200g canned chopped tomatoes; 2 tbsp olive oil (or the tuna oil); 1 garlic clove, sliced; 1/2 tsp chilli flakes; 1/2 tsp sugar; 1 tsp lemon juice or vinegar; 2 tbsp breadcrumbs; salt, black pepper.

Method:
1. Boil spaghetti in well-salted water 1 minute less than the packet says. Save 150ml pasta water.
2. Meanwhile, medium heat: oil, garlic and chilli 60 seconds until pale gold, not brown. Add tomatoes, sugar, 1/2 tsp salt; simmer 6 minutes until glossy.
3. Flake in tuna with its oil. Add drained pasta plus 80ml pasta water; toss hard 60 seconds until sauce clings. Loosen with more water if dry.
4. Off heat: lemon juice, plenty of pepper. Taste for salt.

Pro tip: toast breadcrumbs in a dry pan 2 minutes, shower on top instead of cheese — crunch makes pantry pasta taste cooked, not rescued.
"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
