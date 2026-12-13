import streamlit as st
from food_log import FoodLog


# Application configuration
st.set_page_config(
    page_title="NutriLens - Food Label Analyzer",
    page_icon="🥗",
    layout="wide"
)


# Initialize food log
food_log = FoodLog()


# Temporary demonstration product
SAMPLE_PRODUCT = {
    "name": "Chocolate Milk",
    "barcode": "1234567890123",
    "brand": "Example Brand",
    "image_url": "",
    "ingredients": "Milk, sugar, cocoa",
    "allergens": ["Milk"],
    "nutrition": {
        "calories": 85,
        "sugar": 12,
        "fat": 2,
        "salt": 0.12,
        "protein": 3.5,
        "carbohydrates": 13
    },
    "nutrition_basis": "100 ml"
}


SAMPLE_ANALYSIS = {
    "calories": "Medium",
    "sugar": "High",
    "fat": "Medium",
    "salt": "Low"
}


SAMPLE_SUGGESTIONS = {
    "explanation": (
        "This product contains a relatively high "
        "amount of sugar. Consider an unsweetened "
        "alternative to reduce sugar intake."
    ),
    "alternatives": [
        "Unsweetened milk",
        "Plain yogurt"
    ],
    "recipes": [
        "Homemade cocoa drink",
        "Banana and cocoa smoothie"
    ]
}


def display_nutrition(product, analysis):
    """Display nutritional information."""

    st.subheader("Nutritional Information")

    basis = product.get("nutrition_basis")
    st.caption(f"Values per {basis or 'unknown quantity'}")

    nutrition = product.get("nutrition") or {}

    nutrients = [
        ("Calories", "calories", "kcal"),
        ("Sugar", "sugar", "g"),
        ("Fat", "fat", "g"),
        ("Salt", "salt", "g"),
        ("Protein", "protein", "g"),
        ("Carbohydrates", "carbohydrates", "g")
    ]

    columns = st.columns(3)

    for index, (label, key, unit) in enumerate(nutrients):

        value = nutrition.get(key)

        with columns[index % 3]:
            with st.container(border=True):

                if value is None:
                    st.metric(label, "Unknown")
                else:
                    st.metric(label, f"{value} {unit}")

                status = analysis.get(key)

                if status == "High":
                    st.markdown(":red[High]")
                elif status == "Medium":
                    st.markdown(":orange[Medium]")
                elif status == "Low":
                    st.markdown(":green[Low]")
                elif status == "Unknown":
                    st.caption("Unknown")


def display_product(product, analysis, suggestions):
    """Display product analysis and recommendations."""

    st.divider()

    st.header(product.get("name") or "Unknown Product")

    st.caption(
        f"Brand: {product.get('brand') or 'Unknown'}"
    )

    st.caption(
        f"Barcode: {product.get('barcode') or 'Unavailable'}"
    )

    if product.get("image_url"):
        st.image(product["image_url"], width=180)

    display_nutrition(product, analysis)

    st.divider()

    st.subheader("Ingredients")

    st.write(
        product.get("ingredients")
        or "Ingredient information unavailable."
    )

    st.subheader("Allergen Information")

    allergens = product.get("allergens")

    if allergens:
        st.warning(
            "Reported allergens: " + ", ".join(allergens)
        )
    else:
        st.info(
            "No allergens reported or information "
            "unavailable. Always check the product label."
        )

    st.divider()

    st.subheader("AI Nutrition Explanation")

    st.write(
        suggestions.get("explanation")
        or "Explanation unavailable."
    )

    left, right = st.columns(2)

    with left:
        st.subheader("Healthier Alternatives")

        for alternative in suggestions.get("alternatives", []):
            st.write("•", alternative)

    with right:
        st.subheader("Recipe Suggestions")

        for recipe in suggestions.get("recipes", []):
            st.write("•", recipe)

    st.caption(
        "Suggestions may contain allergens. "
        "Check ingredients before consumption."
    )

    st.divider()

    if st.button("Save to Food Log", type="primary"):

        try:
            food_log.save_product(product)
            st.success("Product saved successfully!")

        except (ValueError, RuntimeError) as error:
            st.error(str(error))


def analyzer_page():
    """Display the food analyzer page."""

    st.header("Food Label Analyzer")

    st.write(
        "Search for a food product to understand "
        "its ingredients and nutritional information."
    )

    st.info(
        "Demonstration mode: Live API and AI modules "
        "will be connected during integration."
    )

    with st.form("search_form"):

        search_type = st.radio(
            "Search by",
            ["Product Name", "Barcode"],
            horizontal=True
        )

        query = st.text_input(
            "Enter product name or barcode"
        )

        submitted = st.form_submit_button(
            "Analyze Product",
            type="primary"
        )

    if submitted:

        st.session_state.pop("selected_product", None)

        query = query.strip()

        if not query:
            st.warning("Please enter a product name or barcode.")

        elif (
            search_type == "Product Name"
            and query.lower() == "chocolate milk"
        ):
            st.session_state.selected_product = SAMPLE_PRODUCT

        elif (
            search_type == "Barcode"
            and query == SAMPLE_PRODUCT["barcode"]
        ):
            st.session_state.selected_product = SAMPLE_PRODUCT

        else:
            st.warning(
                "Demo product not found. Try Chocolate Milk "
                "or barcode 1234567890123."
            )

    if "selected_product" in st.session_state:

        display_product(
            st.session_state.selected_product,
            SAMPLE_ANALYSIS,
            SAMPLE_SUGGESTIONS
        )


def food_log_page():
    """Display previously saved products."""

    st.header("My Food Log")

    st.write("View your previously analyzed food products.")

    try:
        products = food_log.load_products()

        if not products:
            st.info("Your food log is currently empty.")
            return

        st.metric("Total Saved Products", len(products))

        for product in reversed(products):

            name = product.get("name") or "Unknown Product"

            with st.expander(name):

                st.write(
                    "Brand:",
                    product.get("brand") or "Unknown"
                )

                st.write(
                    "Barcode:",
                    product.get("barcode") or "Unavailable"
                )

                st.write(
                    "Saved at:",
                    product.get("saved_at") or "Unknown"
                )

                display_nutrition(product, {})

                st.write(
                    "Ingredients:",
                    product.get("ingredients")
                    or "Unavailable"
                )

    except RuntimeError as error:
        st.error(str(error))


# Sidebar navigation
st.sidebar.title("🥗 NutriLens")

st.sidebar.caption("Understand what you eat.")

page = st.sidebar.radio(
    "Navigation",
    ["Food Analyzer", "Food Log"]
)

st.sidebar.divider()

st.sidebar.caption(
    "Food Label Analyzer | Python Group Project"
)


# Main application
st.title("NutriLens")

st.caption("AI-Powered Food Label Analyzer")

if page == "Food Analyzer":
    analyzer_page()
else:
    food_log_page()


# Footer
st.divider()

st.caption(
    "For educational purposes only. "
    "Not a substitute for professional nutritional advice."
)
