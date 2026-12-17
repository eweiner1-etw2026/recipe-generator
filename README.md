# recipe-generator

__Project Title:__ Recipe Generator

__Project Description:__ A Python program that allows the user to input food items to generate a list of possible recipes using those ingredients. The purpose is for when you want to make dinner from what you already have at home. The program searches a Recipe1M+ database of recipes for the inputted food item and returns a list of recipes that contain those items. The generated recipes will also include nutrition information (calories, macronutrients, etc.). Once a recipe is selected by the user, the program will search a UDSA database for the nutritional information of the ingridents in that recipe to calculate and return the total macronutrients. 

__Project File/Module Structure:__\
recipe_generator/\
│\
├── main.ipynb\
├── build_recipe_csv.py\
├── recipegeneratorcode.py\
├── ingredients.py\
├── test_recipe_logic.py\
├── data.csv\
└── .env

__Project Dependencies/Environments/Libraries:__\
Project Environments:\
Programming language: Python\
Version: 3.14.7\
Development Environment: VS Code and Jupyter Notebook\
Operating systems: Windows and macOS

Project Dependencies:
- Python 3.14.7: Required to execute the program
    - Installation:
      
      Windows
      1. Visit the official Python downloads page: Python 3.14.7 Downloads.
      2. Scroll down to the Files section.
      3. Download the Windows installer (64-bit).
      4. Open the downloaded installer.
      5. Check the box labeled Add Python to PATH.
      6. Click Install Now and wait for installation to finish.
      7. Open Command Prompt and verify the installation by entering: python --version
      8. The output should be Python 3.14.7
     
      MacOS
      1. Visit the official Python downloads page: Python 3.14.7 Downloads.
      2. Scroll down to the Files section.
      3. Download the macOS 64-bit universal2 installer.
      4. Open the downloaded .pkg installer.
      5. Follow the installation instructions.
      6. Open Terminal and verify the installation by entering: python3 --version
      7. The output should be Python 3.14.7
         
- .env file: Stores the USDA API key as an environment variable
    - No installation required. File will be sent directly to maintain API key secrecy.
- USDA API key: Required for accessing FoodData Central
    - No installation required. .env file containing key will be sent directly to maintain API key secrecy.
- recipes_with_nutritional_info.json
    - No installation required. .json file containing data will be sent directly.
- Internet connection: Needed to access USDA FoodData Central API

Project Libraries:\
Built-In (No installation required): 
- os
- json
- csv
- fractions
- pathlib

Third-Party (Installation Required):
- pandas
   - Installation:
      
      Windows
      1. Open Command Prompt.
      2. Enter the following command: py -m pip install pandas
      3. Wait for the installation to finish.
     
      MacOS
      1. Open Terminal.
      2. Enter the following command: python3 -m pip install pandas
      3. Wait for the installation to finish.
    
- requests
   - Installation:
      
      Windows
      1. Open Command Prompt.
      2. Enter the following command: py -m pip install requests
      3. Wait for the installation to finish.
     
      MacOS
      1. Open Terminal.
      2. Enter the following command: python3 -m pip install requests
      3. Wait for the installation to finish.
    
- python-dotenv
   - Installation:
      
      Windows
      1. Open Command Prompt.
      2. Enter the following command: py -m pip python-dotenv
      3. Wait for the installation to finish.
     
      MacOS
      1. Open Terminal.
      2. Enter the following command: python3 -m pip install python-dotenv
      3. Wait for the installation to finish.
    
- pytest
   - Installation:
      
      Windows
      1. Open Command Prompt.
      2. Enter the following command: py -m pip pytest
      3. Wait for the installation to finish.
     
      MacOS
      1. Open Terminal.
      2. Enter the following command: python3 -m pip install pytest
      3. Wait for the installation to finish.

- notebook
   - Installation:
      
      Windows
      1. Open Command Prompt.
      2. Enter the following command: py -m pip notebook
      3. Wait for the installation to finish.
     
      MacOS
      1. Open Terminal.
      2. Enter the following command: python3 -m pip install notebook
      3. Wait for the installation to finish.

Jupyter Notebook Kernel Information:\
Kernel implementation: Python 3 (ipykernel)

__Meeting Project Requirements and Rubric:__\
\
__Part 1 Requirements:__
  1. We have two well-defined classes: class Ingredient and class Recipe. Both of these classes have constructors, attributes, methods, and instance objects. They also have a class composition, where an instance of a class Recipe belongs to an instance of class Ingredient. These are meaningful classes that contain functional logic relevant to the problem of searching databases for either inputted ingredients or selected recipe ingredient nutrional information. These are not empty or trivial structures.
  2. The recipegeneratorcode.py module defines five meaningful, well-defined functions that contribute directly to solving the identified problem. They work to read a CSV file and return a list of recipe objects, ask the user to input least one ingredient and return a list, determine the five shortest recipes that use every inputted ingredient, turn the data insto a list, and display the matches and return the one the user picks.
  3. We use two advanced Python libraries for data and processing, Pandas and Requests. The libraries provide critical functionality to the program and are not used in a superfluous way. The Pandas library allows us to manipulate and analyze tabular data efficiently from the Recipe1M+ database CSV file so we can best search for recipes that contain user-inputted ingredients. The Requests library allows us to send HTTP requests, interact with web resources, and retrieve information from the online USDA FoodData Central database server so ingredient nutritional information can be accessed with our API key.
  4. We include a few distinct exception-handling scenarios for invalid inputs, type errors, and connection errors. We also have two functional Pytest test cases validating program logic within the module test_recipe_logic.py.
  5. We perform meaningful data I/O by reading from a CSV file from a Recipe1M+ database to access potential recipes and web scraping with an .env key to access nutritional data from the online USDA FoodData Central database.
  6. Loop statements, both for and while, are used numerous times throughout both user-defined modules and within the main.ipynb. Many if statements also are used thorughout both user-defined modules and within the main.ipynb. These statements all demonstrate logical control flow.
  7. We use two mutable types: lists and a dictonary. We also use two immutable types: number (int) and string. 
  8. _\_str\_\_()  is implemented in both of our user-defined modules. An additional operator overload, _\_lt\_\_(), is also used. 
  9. A proper docstring, header information, and meaningful comments are included for each module, class, and function. Docstrings are placed immediately below the definition for class and function or at the very beginning of a module.
  10. _\_name\_\_ is used in both of our user-defined modules to distinguish between the main program code and the module code, making it easier to test our code. This allows us to test the individual modules without running the entire program when `__name__ == “__main__”`.

__Part 2 Requirements:__
  1. List comp - Included multiple times in both modules ingredients.py and recipegeneratorcode.py. List comprehension is used to create lists that filter out results from data processing searches and generate a list of accepted results in ingredients.py. List comprehension is also used to find recipes, add correct units, and process user input in recipegeneratorcode.py.
  2. Built-in library - Multiple built-in Python libraries are used, including os, pathlib, json, csv, and fractions. os is used to handle envrionment variables and operating system interactions. pathlib is used to handle file paths. json reads the Recipe1M+ data file. csv writes the recipe information from the JSON file into a CSV file. fractions is used to process fractional ingredient quantities.
  3. Generator expression - A generator expression is used in the module recipegeneratorcode.py under the function find_recipes(). Thise code iterates through each food inputted by the user and generates results one at a time. This allows us to determine if a recipe contains all inputted ingredients.
  4. One special function - We use the special function zip in the module recipegeneratorcode.py. It is used to combine ingredient amounts with their respective units and names from multiple lists.

__Rubric Requirements:__
  1. Program correctness (20 points): Our program executes successfully and produces correct results for representative inputs, including relevant edge cases. Invalid inputs and errors are handled appropriately.
  2. Part 1 requirements (20 points): Our project satisfies all ten Part 1 requirements, including meaningful classes and their relationship, functions, advanced libraries, exception handling, at least two functional PyTest test cases, data I/O, control flow, mutable and immutable types, special methods, documentation, and appropriate use of _\_name\_\_.
  3. Part 2 requirements (10 points): The project meaningfully implements at least four components from Part 2. They are identified in this README.md above.
  4. Proper code structure (5 points): The main program is in main.ipynb, with supporting functions and classes organized into meaningful .py modules.
  4. Meaningful names and consistent formatting (5 points): Variables, functions, classes, and modules use descriptive names that follow Python naming conventions. Formatting is clear and consistent.
  5. Clear docstrings, header information, and meaningful comments (5 points): Modules, classes, and functions are appropriately documented. Comments explain relevant logic and design decisions.
  6. Logical program flow (5 points): Code is readable, logically organized, and avoids unnecessary complexity or duplication.
  7. Comprehensive README.md and submission completeness (8 points):The repository includes all required files and documentation, including data sources, dependencies, environment and kernel information, detailed setup and execution instructions, requirement mappings, and team contributions.
  8. Video: Project pitch (5 points): The first minute clearly explain the problem, intended users, key features, benefits, and what the program achieves. The presentation communicates why someone should use the program.
  9. Video: Live demonstration and technical explanation (7 points): The next few minutes demonstrate the working program with actual inputs and outputs, explain its features, and briefly describe how the notebook, modules, classes, and data connect.

__Instructions for Running Program:__
1. Download or clone the project repository from GitHub.
2. Make sure the following files are located in the same project folder:
  - main.ipynb
  - build_recipe_csv.py
  - recipegeneratorcode.py
  - ingredients.py
  - test_recipe_logic.py
3. Download and install Python 3.14.7 from the official Python website: https://www.python.org/downloads/release/python-3147/
- Windows: Download and run the Windows 64-bit installer. Make sure to select "Add Python to PATH" before installing.
- macOS Download and run the macOS universal2 installer.
4. Verify the installation:
- Windows (Command Prompt):
  `py --version`
- macOS (Terminal):
  `python3 --version`
  
  The expected output is `Python 3.14.7`.
5. Open Command Prompt (Windows) or Terminal (macOS).
6. Install the required third-party Python libraries using the appropriate command:
- Windows:
  `py -m pip install pandas requests python-dotenv pytest notebook`
- macOS:
  `python3 -m pip install pandas requests python-dotenv pytest notebook`

  The standard Python libraries (os, json, csv, fractions, and pathlib) are already included with Python (built-ins) and do not require installation.
7. Download provided .env file in the same folder as all project files.
8. Download provided recipes_with_nutritional_info.json file in the same folder as all project files.
9. Open main.ipynb in Juypter Notebook.
10. Select the Python 3.14.7 kernel.
11. Click Run → Run All Cells.
12. Wait for the recipe dataset to load.
13. Enter the food ingredients you have available, separated by commas.
14. Review the list of matching recipes.
15. Enter the number corresponding to your preferred recipe.
16. For each recipe ingredient, review the USDA FoodData Central search results and select the food item that corresponds with what you inputted. The program will retrieve the nutritional information and calculate the nutritional totals for the selected recipe.
17. (Optional) To verify that the program's functionality is working correctly, you can run the Pytest test cases. Open Command Prompt (Windows) or Terminal (macOS), navigate to the project folder, and enter:
- Windows:
  `py -m pytest -v`
- macOS:
  `python3 -m pytest -v`

  Pytest will execute the functional test cases in `test_recipe_logic.py` and display whether they passed or failed.
18. (Optional) To verify that each module's functionality is working correctly, you can run each module directly. Open Command Prompt (Windows) or Terminal (macOS), navigate to the project folder, and enter:
- Windows:
  `py [module name]`
- macOS:
  `python3 [module name]`

  Do not include brackets.\
  Example:
  - In Windows Command Prompt enter: `py ingredients.py`

__Group Members:__
- Rian Chowdhury (ID: 10460792) - rchowdh2@stevens.edu
- Kaylyn Sullivan (ID: 20006570) - ksulliv3@stevens.edu
- Emily Weiner (ID: 20013972) - eweiner1@stevens.edu

__Contributions:__
- Rian: Coding, testing, and debugging ingredients.py and build_recipe_csv.py modules. Editing README.md.
- Kaylyn: Coding, testing, and debugging recipegeneratorcode.py module. Editing README.md.
- Emily: Coding, testing, and debugging main.ipynb and test_recipe_logic.py module. Writing README.md.

__Project Video Link:__\
YouTube Unlisted Link: https://youtu.be/BNs8nxqjbqk
* Note: Rian's camera was off for screen sharing purposes and Emily's camera was off due to complications with audio.
