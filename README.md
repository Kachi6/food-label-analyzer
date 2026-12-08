# Food Label Analyzer

A beginner-friendly Python application that retrieves food
product information, analyzes nutrition, detects possible
allergens and provides AI-powered food label explanations.

## Technologies

- Python
- Streamlit
- Open Food Facts API
- Gemini API
- Requests
- JSON
- Regular Expressions
- Object-Oriented Programming

## Team Responsibilities

- Member 1: app.py and food_log.py
- Member 2: food_api.py
- Member 3: nutrition.py
- Member 4: ai_service.py

## Shared Product Data Format

All modules must use a dictionary with these keys:

- name
- barcode
- brand
- image_url
- ingredients
- allergens
- nutrition
- nutrition_basis

The nutrition dictionary contains:

- calories (kcal)
- sugar (g)
- fat (g)
- salt (g)
- protein (g)
- carbohydrates (g)

Nutrition values must use the stated nutrition_basis.
Do not mix per-serving and per-100g or per-100ml values.

Missing values must be represented by None.
Missing allergen information does not mean allergen-free.
Barcodes must be stored as strings.

## Module Interfaces

### food_api.py

Class: FoodProduct

- to_dict(): returns the product dictionary.

Class: OpenFoodFactsClient

- search_by_name(name): returns a list of product dictionaries.
- search_by_barcode(barcode): returns a product dictionary
  or None if no product is found.

### nutrition.py

Class: NutritionAnalyzer

- analyze(product): returns a dictionary containing
  calories, sugar, fat and salt assessments.
- detect_allergens(product): returns a list of reported
  allergens or None if information is unavailable.

### ai_service.py

Class: MealSuggestionGenerator

- generate_suggestions(product, analysis): returns a
  dictionary containing:
  - explanation: string
  - alternatives: list of strings
  - recipes: list of strings

### food_log.py

Class: FoodLog

- save_product(product): saves a product to the JSON file.
- load_products(): returns a list of saved products.

### app.py

The main Streamlit application that connects all modules.

## Development Rules

- Keep code simple and beginner-friendly.
- Use the agreed class and method names.
- Handle exceptions appropriately.
- Never hardcode API keys.
- Test each module before submission.
- Do not invent missing nutritional or allergen information.

## Running the Application

pip install -r requirements.txt

python -m streamlit run app.py

## Deadlines

- December 10: Individual module completion.
- December 12: Application integration.
- December 13-14: Testing and corrections.
- December 15-17: Defense preparation.
- December 18: Final submission.
