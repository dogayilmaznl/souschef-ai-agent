from app import app
import json

files = [
    "data/recipes/01_pancakes.txt",
    "data/recipes/02_fried_rice.txt",
    "data/recipes/03_guacamole.txt",
    "data/recipes/04_overnight_oats.txt",
    "data/recipes/05_tomato_soup.txt",
    "data/recipes/06_chicken_wrap.txt",
    "data/recipes/07_banana_bread.txt",
    "data/recipes/08_pesto_pasta.txt",
    "data/recipes/09_shakshuka.txt",
    "data/recipes/10_salad.txt",
    "data/recipes/11_greek_salad.txt",
    "data/recipes/12_chocolate_mug_cake.txt",
    "data/recipes/13_lemonade.txt",
    "data/recipes/14_roasted_vegetables.txt",
    "data/recipes/15_scrambled_eggs.txt",
]


for path in files:
    file = open(path, "r")
    recipe_text = file.read()
    file.close()

    result = app.invoke({"recipe_text": recipe_text})
    final_recipe = result["final_recipe"]

    out_path = "outputs/results/" + path.split("/")[-1].replace(".txt", ".json")
    out = open(out_path, "w")
    json.dump(final_recipe.model_dump(), out, indent=2)
    out.close()

    print("saved to:", out_path)

print("DONE")
