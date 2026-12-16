# Name: Rian Chowdhury, Kaylyn Sullivan, Emily Weiner
# Email: rchowdh2@stevens.edu, ksulliv3@stevens.edu, eweiner1@stevens.edu
# Date: 12/16/2026
# File Name: ingredients.py
# Interpreter: Python 3.14.7
# Description: Module used for importing the Ingredient class.

import os
import requests
from fractions import Fraction
from dotenv import load_dotenv

load_dotenv()

def parse_amount(text):
    """
    This function is used to parse text for ingredient portion data (density).
    """
    if not text:
        return None, '' # NO AMOUNT, NO UNITS
    words = text.split() # USE WHITESPACE AS DELIMITER
    if words and words[0].lower() in ('about', 'approx', 'approx.'): # REMOVE THESE WORDS IF THEY APPEAR IN FRONT
        words = words[1:]
    amount, i, units = 0, 0, ''
    while i < len(words):
        try:
            amount += Fraction(words[i]) # WORKS FOR "1", "1/2", "0.5"
            i += 1
        except ValueError:
            units = ' '.join(words[i:]) # FIRST NON-NUMBER WORD: UNITS START HERE
            break
    if i == 0: # IF NO AMOUNT SPECIFIED
        return None, text.strip()
    units = units.split('(')[0].strip()  # KEEP EVERYTHING BEFORE ANY "(" APPEARS
    return float(amount), units

class Ingredient:
    """
    This class is used to define the food items the user has available, which will subsequently be used as recipe ingredients.
    To construct the instance objects, the program must connect to the USDA FoodData Central database via an API.

    This class has the following class attributes:
        api: The API key, stored in a .env file for security purposes.
        base_url: The URL used to retrieve information from the FoodData Central database.

    This class has the following instance attributes:
        name: The name of the food item (input by the user).
        data_list: A list of the top 5 results when retrieving information from the database (TEMPORARY).
        item_description: The description of the selected item (after narrowing down options).
        item_id: The FoodData Central ID of the selected item (after narrowing down options).
        dataType: The FoodData Central Data Type (Foundation, SR Legacy, Survey (FNDDS), or Branded) of the selected item (after narrowing down options).
        details: The item details retrieved from the database query.
        nutrition_data: All the nutrient data available for the selected item (after narrowing down options).
        portion_data: All the portion data (density) available for the selected item (after narrowing down options).

    This class has the following instance methods:
        __init__: The constructor. Sets the instance attributes according to the other instance methods.
        search: The initial search query for the database. Outputs the top 5 results based on the item name.
        select_item: Allows the user to narrow down their options to 1 result.
        fetch_details: Performs a database query to retrieve item details.
        nutrition: Uses the retrieved item details to return nutritional data for the selected item.
        portions: Uses the retrieved item details to return portion data (density) for the selected item.
        display_nutrient_data: Prints the nutritional data retrieved from the database.
        __str__: Operator overloading for "print".
    """

    # CLASS ATTRIBUTES
    api = os.environ['USDA_API_KEY'] # API KEY WILL BE INCLUDED IN .env FILE
    base_url = 'https://api.nal.usda.gov/fdc/v1'

    # CONSTRUCTOR
    def __init__(self, name):
        self.name = name
        self.data_list = self.search() # INSTANCE METHODS ARE USED TO UPDATE INSTANCE ATTRIBUTES
        selection = self.select_item()
        if selection is not None:
            self.item_description, self.item_id, self.dataType = selection # SETS DESCRIPTION, ID, AND DATA TYPE OF SELECTED RESULT
        else:
            self.item_description, self.item_id, self.dataType = None, None, None
        self.details = self.fetch_details() # A SINGLE API REQUEST IS MADE
        self.nutrition_data = self.nutrition()
        self.portion_data = self.portions()
        del self.data_list # TEMPORARY INSTANCE ATTRIBUTE IS REMOVED ONCE ITEM ID AND NUTRITIONAL DATA ARE RETRIEVED

    # INSTANCE METHODS
    def search(self):
        try:
            full_url = f'{self.base_url}/foods/search'
            search_parameters = {'api_key': self.api, 'query': self.name, 'pageSize': 50}
            response = requests.get(full_url, params = search_parameters, timeout = 10)
        except requests.exceptions.RequestException: # COVERS CONNECTION ERRORS AND TIMEOUTS
            print('Connection Error')
            return []
        if response.status_code == 200: # STATUS CODE 200 INDICATES SUCCESSFUL CONNECTION TO DATABASE
            data = response.json()
            print('\n')
            foods = data.get('foods', [])
            standard = [f for f in foods if f.get('dataType') != 'Branded'] # LIMIT RESULTS TO TOP 5, AVOID "Branded" FOODS IF POSSIBLE
            if standard:
                foods = standard[:5]
            else:
                foods = foods[:5]
                if foods:
                    print('No standard results found; showing branded products instead.')
            for food in foods: # get METHOD RETRIEVES DICTIONARY VALUES BASED ON KEY NAME, WITHOUT RISK OF KeyError
                print(f'Description: {food.get('description')}')
                print(f'FDC ID: {food.get('fdcId')}')
                print('---')
            return [food for food in foods]
        else:
            print(f'Error: {response.status_code}')
            return []

    def select_item(self):
        if not self.data_list:
            return None
        x = input(f'\nSelect an option (1-{len(self.data_list)}), or press 0 to try again: ')
        if not x.isdigit():
            print('Invalid: must input a number')
            return None
        int_x = int(x)
        if int_x == 0:
            self.name = input('Please enter the name of the item: ')
            self.data_list = self.search()
            return self.select_item() # RETURN THE RETRY'S RESULT
        if not 1 <= int_x <= len(self.data_list): # WORKS FOR RESULTS WITH LESS THAN 5 ENTRIES
            print(f'Invalid: must be a number from 1-{len(self.data_list)}')
            return None
        selected = self.data_list[int_x - 1]
        return [selected.get('description'), selected.get('fdcId'), selected.get('dataType')]

    def fetch_details(self):
        if self.item_id is None: # IF NOTHING IS SELECTED, NO API CALL IS MADE
            return {}
        try:
            response = requests.get(f'{self.base_url}/food/{self.item_id}',
                                    params = {'api_key': self.api}, timeout = 10)
        except requests.exceptions.RequestException: # COVERS CONNECTION ERRORS AND TIMEOUTS
            print('Connection Error')
            return {}
        if response.status_code != 200:
            print(f'Error: {response.status_code}')
            return {}
        return response.json()

    def nutrition(self):
        return self.details.get('foodNutrients', [])

    def portions(self):
        details = self.details
        if not details:
            return []

        if details.get('dataType') == 'Branded':
            grams = details.get('servingSize')
            unit = details.get('servingSizeUnit')
            amount, label = parse_amount(details.get('householdServingFullText'))
            if not grams or not amount or not label: # HANDLES MISSING/ODD LABELS
                return []
            return [[grams / amount, f'{unit} per {label}']]

        density = []
        for p in details.get('foodPortions', []):
            grams = p.get('gramWeight')
            if not grams:
                continue
            unit_name = (p.get('measureUnit') or {}).get('name')
            if p.get('portionDescription'): # dataType "Survey" USES portionDescription
                amount, label = parse_amount(p['portionDescription'])
                amount = amount or 1
            elif unit_name and unit_name != 'undetermined': # dataType "Foundation"
                amount = p.get('amount') or 1
                label = f"{unit_name}, {p['modifier']}" if p.get('modifier') else unit_name
            else: # dataType "SR Legacy"
                amount = p.get('amount') or 1
                label = p.get('modifier') or 'unknown'
            label = label.split('(')[0].strip()
            density.append([grams / amount, f'g per {label}'])
        return density

    def display_nutrient_data(self):
        if not self.nutrition_data:
            print('No nutrient data is available.')
        else:
            print('Nutrients per 100 g/mL:\n') # PRINT ALL AVAILABLE NUTRITIONAL DATA FOR SELECTED RESULT
            for nutrient in self.nutrition_data:
                name = nutrient.get('nutrient', {}).get('name')
                amount = nutrient.get('amount')
                unit = nutrient.get('nutrient', {}).get('unitName')
                if amount is not None:
                    print(f'{name}: {amount} {unit}')

    # OPERATOR OVERLOADING
    def __str__(self): # WILL PRINT SELECTED ITEM NAME, DESCRIPTION, AND ID
        return f'Name: {self.name}\nDescription: {self.item_description}\nFoodData Central ID: {self.item_id}\nData Type: {self.dataType}'

# THE TEST CODE BELOW WILL NOT RUN IF THE MODULE IS IMPORTED
if __name__ == '__main__':
    x = input('Please enter the name of the item: ')
    test_ingredient = Ingredient(x)
    print('\n')
    print(test_ingredient)
    print('\n')
    test_ingredient.display_nutrient_data()
    print('\n')
    print(test_ingredient.portion_data)
    print('\n')
    for key in test_ingredient.__dict__:
        print(key) # PRINTS ALL OF THE INSTANCE ATTRIBUTES THAT CURRENTLY EXIST FOR THE OBJECT (KEYS)
    print('\n')

    print('\n')
    y = input('Please enter the name of another item: ')
    test_ingredient2 = Ingredient(y)
    print('\n')
    print(test_ingredient2)
    print('\n')
    test_ingredient2.display_nutrient_data()
    print('\n')
    print(test_ingredient2.portion_data)
    print('\n')
