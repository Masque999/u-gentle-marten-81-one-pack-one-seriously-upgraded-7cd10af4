"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to
$MAKEFUN_OUTPUT_DIR/entry.txt (1-1000 UTF-8 characters).
Pure standard library; deterministic; writes only to the output dir.
"""

import os

RECIPE = (
    "Brown-butter miso bowl. "
    "Base: 1 pack (85 g) chicken instant noodles, sachet in. "
    "Broth: 1 tbsp white miso, 15 g butter, 1 tsp sesame oil, 1 tsp rice vinegar, "
    "1 tsp chilli crisp, 1/2 tsp sugar. "
    "Protein: 60 g sliced pork belly. "
    "Veg: 1 spring onion; 30 g spinach. "
    "Egg: 1 egg, 6 1/2 min, yolk jammy. "
    "Top: 1/2 sheet nori; 1 tsp sesame seeds. "
    "Method: 1) Egg: boiling water 6 1/2 min, ice water, peel, halve. "
    "2) Butter in pan, medium, 2 min till nutty brown; fry pork 3 min till crisp. "
    "3) Broth: 400 ml water + sachet, simmer 2 min; whisk miso in off boil, "
    "add oil, vinegar, sugar, chilli crisp. "
    "4) Noodles apart, 500 ml water, 2 1/2 min; drain. "
    "5) Bowl: noodles, broth, pork, spinach, egg, nori, sesame, spring onion; "
    "eat at once. "
    "Variations: veggie: 80 g mushrooms in the brown butter, second egg; "
    "hot-sour: lime for vinegar, double chilli crisp, 1 tbsp crushed peanuts. "
    "Tips: noodles apart, drained, so broth stays rich and noodles springy; "
    "never boil miso hard; eat in 5 minutes or noodles go soft."
)


def main() -> None:
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"entry length {len(text)} out of range"
    assert text.strip(), "entry must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
