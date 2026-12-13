"""Retrieve food labels from Open Food Facts."""
import re
import requests


class FoodProduct:
    def __init__(self, data):
        self.data = data

    def to_dict(self):
        data = self.data
        nutrients = data.get('nutriments') or {}
        # Open Food Facts uses _100g fields for its 100 g/100 ml data.
        # Do not guess the basis when the product does not specify it.
        quantity = str(data.get('nutrition_data_per') or '').lower().replace(' ', '')
        basis = {'100g': '100 g', '100ml': '100 ml'}.get(quantity)
        # The API's 100g convention can also cover liquids. Only classify
        # when the declared basis is supported; retain the API convention.
        keys = {'calories': 'energy-kcal', 'sugar': 'sugars',
                'fat': 'fat', 'salt': 'salt', 'protein': 'proteins',
                'carbohydrates': 'carbohydrates'}
        nutrition = {}
        for key, source in keys.items():
            value = nutrients.get(source + '_100g')
            try:
                value = float(value)
                nutrition[key] = value if 0 <= value < float('inf') else None
            except (TypeError, ValueError):
                nutrition[key] = None
        tags = data.get('allergens_tags')
        allergens = [tag.split(':', 1)[-1].replace('-', ' ').title()
                     for tag in tags if isinstance(tag, str)] if tags else None
        return {'name': data.get('product_name') or 'Unknown Product',
                'barcode': str(data.get('code') or ''),
                'brand': data.get('brands'), 'image_url': data.get('image_front_url'),
                'ingredients': data.get('ingredients_text'), 'allergens': allergens,
                'nutrition': nutrition, 'nutrition_basis': basis}


class OpenFoodFactsClient:
    BASE = 'https://world.openfoodfacts.org'
    FIELDS = ('code,product_name,brands,image_front_url,ingredients_text,'
              'allergens_tags,nutriments,nutrition_data_per')

    def _request(self, path, params):
        try:
            response = requests.get(self.BASE + path, params=params,
                                    headers={'User-Agent': 'NutriLens/1.0 (educational project)'},
                                    timeout=20)
            if response.status_code == 404 and path.startswith('/api/v2/product/'):
                return {'status': 0}
            response.raise_for_status()
            data = response.json()
            if not isinstance(data, dict):
                raise ValueError('Invalid response')
            return data
        except (requests.RequestException, ValueError) as error:
            raise RuntimeError('Unable to retrieve food data. Please try again.') from error

    def search_by_barcode(self, barcode):
        barcode = str(barcode).strip()
        if not re.fullmatch(r'(?:[0-9]{8}|[0-9]{12,14})', barcode):
            raise ValueError('Enter a valid 8, 12, 13 or 14 digit barcode.')
        data = self._request('/api/v2/product/' + barcode + '.json', {'fields': self.FIELDS})
        if data.get('status') != 1 or not data.get('product'):
            return None
        return FoodProduct(data['product']).to_dict()

    def search_by_name(self, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError('Enter a product name.')
        data = self._request('/cgi/search.pl', {'search_terms': name.strip(),
                             'search_simple': 1, 'action': 'process', 'json': 1,
                             'page_size': 10, 'fields': self.FIELDS})
        return [FoodProduct(item).to_dict() for item in data.get('products', [])
                if isinstance(item, dict) and item.get('product_name')]
