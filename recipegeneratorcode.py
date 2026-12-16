# Name: Rian Chowdhury, Kaylyn Sullivan, Emily Weiner
# Email: rchowdh2@stevens.edu, ksulliv3@stevens.edu, eweiner1@stevens.edu
# Date: 12/16/2026
# File Name: recipegeneratorcode.py
# Interpreter: Python 3.14.7
# Description: User types in foods, a recipe is given back to them

from ingredients import Ingredient
import pandas as pd

# KEY NUTRIENTS TO DISPLAY
KEY_NUTRIENTS = [("Energy", "kcal", "Calories"), ("Protein", "g", "Protein"),
                 ("Total lipid (fat)", "g", "Total Fat"),
                 ("Fatty acids, total saturated", "g", "Saturated Fat"),
                 ("Cholesterol", "mg", "Cholesterol"), ("Sodium, Na", "mg", "Sodium"),
                 ("Carbohydrate, by difference", "g", "Total Carbohydrate"),
                 ("Fiber, total dietary", "g", "Dietary Fiber"),
                 ("Total Sugars", "g", "Total Sugars")]

# CONVERSION FACTORS AND UNIT ALIASES
WEIGHT_G = {"g": 1, "kg": 1000, "ounce": 28.35, "pound": 453.6}
VOLUME_ML = {"cup": 236.6, "tablespoon": 14.79, "teaspoon": 4.93, "fl. oz": 29.57,
             "ml": 1, "liter": 1000, "pint": 473.2, "quart": 946.4, "gallon": 3785,
             "pinch": 0.31, "dash": 0.62, "drop": 0.05, "shot": 44.4}
ALIASES = {"cups": "cup", "c": "cup", "tbsp": "tablespoon", "tablespoons": "tablespoon",
           "tsp": "teaspoon", "teaspoons": "teaspoon", "fl": "fl. oz", "mlt": "ml"}
NAME_ALIASES = {"Sugars, Total": "Total Sugars", "Sugars, Total NLEA": "Total Sugars"}

def label_unit(label):
    """
    'g per cup, sliced' -> 'cup'. None if the label isn't grams per a volume unit.
    """
    parts = label.split(" per ", 1)
    if len(parts) != 2 or parts[0].lower() not in ("g", "grm"):
        return None # SKIPS "MLT per cup": mL, NOT GRAMS
    words = parts[1].replace(",", " ").replace("(", " ").split()
    if not words:
        return None
    word = ALIASES.get(words[0].lower(), words[0].lower())
    return word if word in VOLUME_ML else None # SKIPS "fruit", "RACC", etc.

def grams_per_ml(portion_data):
    """
    Returns the density (g/mL) from the first portion that's grams per a volume unit,
    or None if no usable portion exists.
    """
    for grams, label in portion_data:
        unit = label_unit(label)
        if unit:
            return grams / VOLUME_ML[unit]
    return None # NO USABLE PORTION FOUND; to_grams() APPLIES THE WATER FALLBACK

def to_grams(amount, unit, ingredient):
    """
    Converts a recipe ingredient's amount to grams.
    Weight units (g, kg, ounce, pound) are converted directly using fixed factors.
    Volume units (cup, tablespoon, teaspoon, etc.) are converted to mL, then to grams
    using the ingredient's density from its USDA portion data. If no usable portion
    data exists, the density of water (1 g/mL) is assumed.

    Parameters:
        amount: The quantity of the ingredient (float).
        unit: The recipe unit (e.g. "cup", "ounce").
        ingredient: The Ingredient object, used for its portion_data.

    Returns a tuple (grams, approx):
        grams: The weight in grams, or None if the unit cannot be converted.
        approx: True if the water density estimate was used, False otherwise.
    """
    if unit in WEIGHT_G:
        return amount * WEIGHT_G[unit], False
    if unit in VOLUME_ML:
        density = grams_per_ml(ingredient.portion_data)
        approx = density is None
        if approx:
            density = 1.0  # USE WATER DENSITY AS A FALLBACK
        return amount * VOLUME_ML[unit] * density, approx
    return None, False # CANNOT CONVERT UNITS SUCH AS "scoop", "glass", "bushel"

def print_nutrition_summary(recipe):
    """
    Prints the label-style totals and any notes for a converted recipe.
    """
    totals, notes = recipe.nutrition_totals()
    print("Nutrition for the whole recipe (all servings combined):")
    for name, unit, label in KEY_NUTRIENTS:
        value = totals.get((name, unit))
        if value is not None:
            print(f"{label}: {value:.1f} {unit}")
    for note in notes:
        print("Note:", note)

class Recipe:
    """Stores one recipe: name, amounts, units, ingredients and steps"""

    def __init__(self, name, amounts, units, ingredients, steps):
        self.name = name
        self.amounts = amounts
        self.units = units
        self.ingredients = ingredients
        self.steps = steps

    def uses(self, food):
        """Prevents incorrect matching (ham won't match graham)"""
        for ingredient in self.ingredients:
            if (" " + food) in (" " + ingredient):
                return True
        return False

    def ingredient_conversion(self):
        """Converts ingredients list from list of strings to list of objects of Ingredient class"""
        converted_ingredients = []
        for i in self.ingredients:
            print(f"\nRecipe ingredient: {i}")
            converted_i = Ingredient(i) # COMPOSITION
            converted_ingredients.append(converted_i)
        self.ingredients = converted_ingredients

    def nutrition_totals(self):
        """Returns ({(nutrient name, unit): total}, [notes]) for the whole recipe."""
        totals, notes = {}, []
        for amount, unit, ingredient in zip(self.amounts, self.units, self.ingredients):
            grams, approx = to_grams(amount, unit, ingredient)
            if grams is None or not ingredient.nutrition_data:
                notes.append(f"Skipped {ingredient.name} (no usable unit or data)")
                continue
            if approx:
                notes.append(f"{ingredient.name}: density estimated as water")
            energy_counted = False
            for n in ingredient.nutrition_data:
                value = n.get("amount")
                info = n.get("nutrient", {})
                name, unit_name = info.get("name") or "", info.get("unitName")
                if value is None:
                    continue
                if name.startswith("Energy"): # FOODS LIST CALORIES UNDER DIFFERENT NAMES; COUNT ONLY THE FIRST kcal VALUE
                    if unit_name != "kcal" or energy_counted:
                        continue
                    name, energy_counted = "Energy", True
                name = NAME_ALIASES.get(name, name)
                key = (name, unit_name)
                totals[key] = totals.get(key, 0) + value * grams / 100
        return totals, notes

    def __str__(self):
        text = f"{self.name}\n\nIngredients:\n"
        rows = zip(self.amounts, self.units, self.ingredients) #line up amount, unit, ingredient
        for amount, unit, ingredient in rows:
            text = text + f"- {amount} {unit} {ingredient}\n"
        text = text + "\nSteps:\n"
        for number, step in enumerate(self.steps):
            text = text + f"{number + 1}. {step}\n" #count from 1
        return text

    def __lt__(self, other):
        """Fewer ingredients counts as less than"""
        return len(self.ingredients) < len(other.ingredients)

def fix_amount(amount, unit):
    """Turns text amount into a number"""
    fractions = {"12.0": 0.5, "14.0": 0.25, "34.0": 0.75, #fix broken fractions 1/2 became 12
                 "13.0": 0.33, "23.0": 0.67, "18.0": 0.13,
                 "38.0": 0.38, "58.0": 0.63, "78.0": 0.88}
    small_units = {"cup", "teaspoon", "tablespoon"}
    if unit in small_units and amount in fractions:
        return fractions[amount]
    return round(float(amount), 2)

def load_recipes(file_name):
    """Reads the CSV file and returns a list of Recipe objects"""
    table = pd.read_csv(file_name)
    rows = zip(table.loc[:, "Name"],
               table.loc[:, "Ingredient Quantities"],
               table.loc[:, "Ingredient Units"],
               table.loc[:, "Ingredient Names"],
               table.loc[:, "Steps"])
    recipes = []
    for name, amounts, units, ingredients, steps in rows:
        units = units.split(";;") #the items in the data are split by ;;
        amounts = amounts.split(";;")
        amounts = [fix_amount(amount, unit)
                   for amount, unit in zip(amounts, units)]
        recipes.append(Recipe(name, amounts, units,
                              ingredients.split(";;"),
                              steps.split(";;")))
    return recipes

def ask_for_foods():
    """Asks until the user types at least one food, returns a list"""
    foods = []
    while len(foods) == 0:
        text = input("Type your ingredients, separated by commas: ")
        text = text.lower()
        foods = [food.strip() for food in text.split(",")
                 if food.strip() != ""]
    return foods

def find_recipes(recipes, foods):
    """Returns the 5 shortest recipes that use every food, no repeats"""
    matches = [recipe for recipe in recipes
               if all((recipe.uses(food) for food in foods))]
    matches.sort()
    results = []
    names = set()
    for recipe in matches:
        if recipe.name not in names: #skip repeats
            results.append(recipe)
            names.add(recipe.name)
        if len(results) == 5:
            break
    return results

def choose_recipe(matches):
    """Shows the matches and returns the one the user picks"""
    for number, recipe in enumerate(matches):
        count = len(recipe.ingredients)
        print(f"{number + 1}. {recipe.name} ({count} ingredients)")
    while True:
        choice = input(f"Pick a recipe (1-{len(matches)}): ")
        try:
            number = int(choice)
            if 1 <= number <= len(matches):
                return matches[number - 1]
            print(f"Pick a number from 1-{len(matches)}")
        except ValueError: #user didn't type a number
            print("Type a number")

#only runs when this file is run directly, not when imported
if __name__ == "__main__":
    all_recipes = load_recipes("data.csv")
    matches = find_recipes(all_recipes, ask_for_foods())
    if len(matches) == 0:
        print("No recipes use all of those ingredients")
    else:
        x = choose_recipe(matches)
        print(x)
        print("\nNow gathering nutritional information on the recipe's ingredients:")
        x.ingredient_conversion()
        print("\n")
        for i in x.ingredients:
            print(f"Nutrition data for {i.name}:")
            i.display_nutrient_data()
            print("\n")
        print_nutrition_summary(x)
