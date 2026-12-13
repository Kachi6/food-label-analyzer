# NutriLens - AI-Powered Food Label Analyzer

NutriLens is a Python-based application that helps users understand food labels, nutritional information, and ingredients.

The application retrieves real product information from Open Food Facts and uses Google Gemini AI to provide simplified nutritional explanations, healthier alternatives, and recipe suggestions.

## Features

- Search food products by name or barcode.
- View ingredients and nutritional information.
- Classify calories, sugar, fat, and salt.
- Display reported allergens.
- Generate AI-powered nutritional explanations.
- Suggest healthier alternatives and recipes.
- Save products to a persistent JSON food log.
- Handle invalid inputs, missing data, and API failures.

## Technologies Used

- Python
- Streamlit
- Requests
- JSON
- Regular Expressions
- Python-dotenv
- Open Food Facts API
- Google Gemini API

## Project Structure

    food-label-analyzer/
    ├── .streamlit/
    │   └── config.toml
    ├── app.py
    ├── food_api.py
    ├── nutrition.py
    ├── ai_service.py
    ├── food_log.py
    ├── food_log.json
    ├── requirements.txt
    ├── .env.example
    ├── .gitignore
    └── README.md

The local .env and food_log.json files are excluded
from version control.

## Module Responsibilities

| Module        | Responsibility                                    |
| ------------- | ------------------------------------------------- |
| app.py        | User interface and application integration        |
| food_api.py   | Product retrieval and barcode validation          |
| nutrition.py  | Nutritional classification and reported allergens |
| ai_service.py | AI explanations and recommendations               |
| food_log.py   | JSON file storage and retrieval                   |

## Installation

Python 3.13 was used during development.

Clone the repository:

    git clone https://github.com/Kachi6/food-label-analyzer.git

Access to the private repository is required.

Navigate into the project directory:

    cd food-label-analyzer

Create a virtual environment:

    python -m venv venv

Activate the virtual environment on Windows CMD:

    venv\Scripts\activate

Install dependencies:

    python -m pip install -r requirements.txt

## API Configuration

Create a Gemini API key at:

https://aistudio.google.com/apikey

Copy the environment template:

    copy .env.example .env

Open .env and replace the placeholder with your
actual Gemini API key.

Never share or commit your API key.

The tested Gemini model is gemini-3.1-flash-lite.

## Running the Application

    python -m streamlit run app.py

Open the following address in your browser:

http://localhost:8501

## How to Use

1. Select Product Name or Barcode.
2. Enter a food product name or barcode.
3. Click Analyze Product.
4. Select the matching product if multiple results appear.
5. Review nutritional information and ingredients.
6. Check reported allergens.
7. Generate AI explanations and suggestions.
8. Save the product to the food log if desired.
9. Open Food Log to view saved products.

## Python Concepts Applied

### Object-Oriented Programming

The application uses classes to organize its
functionality:

- FoodProduct
- OpenFoodFactsClient
- NutritionAnalyzer
- MealSuggestionGenerator
- FoodLog

### File Handling

JSON files are used to store and retrieve previously
analyzed food products.

### Exception Handling

Try-except blocks handle API failures, invalid inputs,
missing information, and file-related errors.

### Regular Expressions

Regular expressions validate barcode formats.
Supported lengths are 8, 12, 13, and 14 digits.

### Functions and Data Structures

Functions, dictionaries, lists, loops, and conditional
statements are used throughout the application.

## Testing

The development team reported successful completion
of 18 end-to-end application checks, covering product
searches, nutritional analysis, AI recommendations,
input validation, and persistent food storage.

## Limitations

- Internet access is required for live API requests.
- Product information depends on Open Food Facts.
- Some products may have incomplete nutritional data.
- Gemini responses depend on model availability and quota.
- AI recommendations may contain inaccuracies.
- Nutritional classifications are educational.
- Calorie thresholds are illustrative project rules.
- Reported allergens may be incomplete.
- Barcode validation checks format, not checksum validity.
- Food logs are stored locally in JSON format.

## Disclaimer

NutriLens is an educational application and is not
a substitute for professional nutritional or medical
advice. Users should always check physical food labels,
especially when managing food allergies.

## Acknowledgements

- Open Food Facts
- Google Gemini
- Streamlit
- Python

Developed as a Python group project.
