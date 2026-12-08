import json
from pathlib import Path
from datetime import datetime


class FoodLog:
    def __init__(self, filename=None):
        if filename is None:
            self.file_path = Path(__file__).resolve().parent / "food_log.json"
        else:
            self.file_path = Path(filename)

    def load_products(self):
        """Load previously saved food products."""

        try:
            with self.file_path.open("r", encoding="utf-8") as file:
                products = json.load(file)

            if not isinstance(products, list):
                raise RuntimeError("Invalid food log format.")

            if not all(isinstance(item, dict) for item in products):
                raise RuntimeError("Invalid product records in food log.")

            return products

        except FileNotFoundError:
            return []

        except json.JSONDecodeError as error:
            raise RuntimeError(
                "The food log contains invalid JSON."
            ) from error

        except (OSError, UnicodeError) as error:
            raise RuntimeError(
                "Unable to read the food log."
            ) from error

    def save_product(self, product):
        """Save a food product to the JSON food log."""

        if not isinstance(product, dict):
            raise ValueError("Product must be a dictionary.")

        if not product.get("name"):
            raise ValueError("Product name is required.")

        products = self.load_products()

        record = product.copy()
        record["saved_at"] = datetime.now().isoformat(
            timespec="seconds"
        )

        products.append(record)

        try:
            content = json.dumps(
                products,
                indent=4,
                ensure_ascii=False,
                allow_nan=False
            )

            temporary_file = self.file_path.with_suffix(".json.tmp")

            temporary_file.write_text(
                content,
                encoding="utf-8"
            )

            temporary_file.replace(self.file_path)

            return True

        except (OSError, TypeError, ValueError) as error:
            raise RuntimeError(
                "Unable to save the food product."
            ) from error
