# Name: Rian Chowdhury, Kaylyn Sullivan, Emily Weiner
# Email: rchowdh2@stevens.edu, ksulliv3@stevens.edu eweiner1@stevens.edu
# Date: 12/16/2026
# File name: test_recipe_logic.py
# Python interpreter: Python 3.14.7
# Description: A Python program that uses Pytest test cases to validate program locgic for the recipe generator. It tests two functions: find_recipes() and to_grams()

import os # Imports built-in Python operating system module to allow for file path and environment variable handling.
os.environ.setdefault("USDA_API_KEY", "test-key") # Provides a placeholder key since USDA API key is not needed.

import pytest # Import Pytest for parameterized testing.
from recipegeneratorcode import Recipe, find_recipes, to_grams # Import the Python module and its functions that are being tested.

def test_find_recipes(): # Checks that find_recipes returns recipes containing all requested foods. Pytest recognizes this function because its name starts with test_.

    # Create sample recipes so the test does not need to load the full recipe dataset.
    recipes = [
        # This recipe contains both requested ingredients, bread and cheese. It should be listed first for being the shortest recipe that matches all ingredients.
        Recipe("Cheese sandwich", [2, 1], ["slice", "slice"],
               ["bread", "cheese"], ["Put cheese on bread."]),

        # This recipe contains bread but not cheese, so it should not be returned.
        Recipe("Bread and tomato", [2, 1], ["slice", "whole"],
               ["bread", "tomato"], ["Combine ingredients."]),

        # This recipe contains both requested ingredients, as well as butter. It should be listed second for being a longer recipe that contains all ingredients.
        Recipe("Grilled cheese", [2, 1, 1], ["slice", "slice", "tbsp"],
               ["bread", "cheese", "butter"], ["Grill the sandwich."]),
    ]

    results = find_recipes(recipes, ["bread", "cheese"]) # Searches the sample recipes for recipes containing both bread and cheese.

    assert len(results) == # Checks that exactly two recipes match the requested ingredients.

    assert results[0].name == "Cheese sandwich" # Checks that the first matching recipe is Cheese sandwich.

    assert results[1].name == "Grilled cheese" # Checks that the second matching recipe is Grilled cheese.

def test_to_grams(): # Checks that to_grams converts measurements into grams as expected. Pytest recognizes this function because its name starts with test_.
    
    ingredient = type("TestIngredient", (), {"portion_data": []})() # Creates a simple test ingredient with an empty portion_data list to avoid needing to retrieve ingredient information with the USDA API.

    grams, approx = to_grams(2, "kg", ingredient) # Converts 2 kilograms into grams using the program's conversion function.

    assert grams == 2000 # Checks that 2 kilograms equals 2,000 grams.

    assert approx is False # Checks that direct unit conversion is not marked as approximate.

    grams, approx = to_grams(1, "cup", ingredient) # Converts 1 cup into grams. Since there is no portion data, the function uses its fallback.

    assert grams == pytest.approx(236.6) # Checks that the result is approximately 236.6 grams. # pytest.approx allows for small differences caused by decimal calculations.

    assert approx is True # Checks that the fallback conversion is marked as approximate.

if __name__ == "__main__": # Checks if the module file is being run directly.
    print("Begin Test") # Prints statement before test begins.
    pytest.main(["-v", "-s", "test_recipe_logic.py"]) # Runs pytest test runner directly.
    print("End Test") # Prints statement after test ends.
