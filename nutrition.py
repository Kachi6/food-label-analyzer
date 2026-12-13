"""Simple educational nutrition classifications."""
import math


class NutritionAnalyzer:
    # UK-style traffic-light thresholds per 100 g or 100 ml.
    LIMITS = {
        '100 g': {'sugar': (5, 22.5), 'fat': (3, 17.5), 'salt': (0.3, 1.5)},
        '100 ml': {'sugar': (2.5, 11.25), 'fat': (1.5, 8.75), 'salt': (0.3, 0.75)}
    }

    def analyze(self, product):
        nutrition = product.get('nutrition') or {}
        limits = self.LIMITS.get(product.get('nutrition_basis'))
        result = {}
        for key in ('calories', 'sugar', 'fat', 'salt'):
            result[key] = 'Unknown'
            if limits is None:
                continue
            try:
                value = float(nutrition.get(key))
                if not math.isfinite(value) or value < 0:
                    continue
            except (TypeError, ValueError):
                continue
            # Calories use illustrative project rules, not official thresholds.
            low, high = (40, 400) if key == 'calories' else limits[key]
            result[key] = 'Low' if value <= low else 'Medium' if value <= high else 'High'
        return result

    def detect_allergens(self, product):
        allergens = product.get('allergens')
        if not isinstance(allergens, list):
            return None
        return [item for item in allergens if isinstance(item, str) and item.strip()]
