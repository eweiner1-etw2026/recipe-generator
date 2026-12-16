# Name: Rian Chowdhury, Kaylyn Sullivan, Emily Weiner
# Email: rchowdh2@stevens.edu, ksulliv3@stevens.edu, eweiner1@stevens.edu
# Date: 12/16/2026
# File Name: build_recipe_csv.py
# Interpreter: Python 3.14.7
# Description: Module used for building the Recipe CSV file.

import json
import csv
from fractions import Fraction

def build_csv(json_path = "recipes_with_nutritional_info.json", csv_path = "data.csv"):
    """Builds the recipe CSV from the Recipe1M nutrition JSON."""
    with open(json_path, encoding = "utf-8") as f:
        recipes = json.load(f)
    with open(csv_path, "w", newline = "", encoding = "utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["Name", "Ingredient Quantities", "Ingredient Units", "Ingredient Names", "Steps"]) 

        for r in recipes:
            name = r.get("title")
            steps_raw = r.get("instructions")
            ingredients_list_raw = r.get("ingredients")
            quantities_raw = r.get("quantity")
            units_raw = r.get("unit")

            steps = []
            ingredients_list = []
            quantities_list = []
            units_list = []
            for i in ingredients_list_raw:
                for key, value in i.items():
                    ingredients_list.append(value)
            for i in quantities_raw:
                for key, value in i.items():
                    try:
                        # WILL CONVERT FRACTIONS/MIXED NUMBERS TO DECIMALS FOR EASIER INTERPRETATION LATER
                        quantities_list.append(str(float(sum(Fraction(part) for part in value.split()))))
                    except Exception: # ANY QUANTITIES WITHIN A RANGE (EX: 1/8-1/4) WILL BE IGNORED (WHICH WILL IGNORE THE RECIPE ALTOGETHER)
                        continue
            for i in units_raw:
                for key, value in i.items():
                    units_list.append(value)
            for i in steps_raw:
                for key, value in i.items():
                    steps.append(value)

            # ONLY ADD ROWS FOR RECIPES WHERE THE QUANTITIES, UNITS, AND INGREDIENTS ARE ALL CONSISTENT (RECIPES WITH RANGED QUANTITIES ARE IGNORED)
            x = (len(quantities_list) == len(units_list))
            y = (len(quantities_list) == len(ingredients_list))

            if x and y:
                writer.writerow([name, 
                                ";;".join(quantities_list), 
                                ";;".join(units_list), 
                                ";;".join(ingredients_list), 
                                ";;".join(steps)])

if __name__ == "__main__":
    build_csv()
    print("CSV built successfully.")
