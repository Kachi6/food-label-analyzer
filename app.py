"""NutriLens: Streamlit interface for the food label analyzer."""
import streamlit as st
from food_api import OpenFoodFactsClient
from nutrition import NutritionAnalyzer
from ai_service import MealSuggestionGenerator
from food_log import FoodLog

st.set_page_config(page_title='NutriLens - Food Label Analyzer', page_icon='🥗', layout='wide')
food_log = FoodLog()
api = OpenFoodFactsClient()
analyzer = NutritionAnalyzer()


def display_nutrition(product, analysis):
    st.subheader('Nutritional Information')
    basis = product.get('nutrition_basis')
    st.caption(f'Values per {basis}' if basis else 'API reference values; exact quantity basis unconfirmed.')
    nutrients = product.get('nutrition') or {}
    columns = st.columns(3)
    fields = [('Calories', 'calories', 'kcal'), ('Sugar', 'sugar', 'g'),
              ('Fat', 'fat', 'g'), ('Salt', 'salt', 'g'),
              ('Protein', 'protein', 'g'), ('Carbohydrates', 'carbohydrates', 'g')]
    colors = {'High': 'red', 'Medium': 'orange', 'Low': 'green'}
    for index, (label, key, unit) in enumerate(fields):
        with columns[index % 3]:
            with st.container(border=True):
                value = nutrients.get(key)
                st.metric(label, 'Unknown' if value is None else f'{value} {unit}')
                status = analysis.get(key)
                if status in colors:
                    st.markdown(f':{colors[status]}[{status}]')
                elif status == 'Unknown':
                    st.caption('Classification unavailable')
    st.caption('Educational classifications; calorie thresholds are illustrative, not official dietary guidance.')


def display_product(product):
    analysis = analyzer.analyze(product)
    st.divider()
    st.header(product.get('name') or 'Unknown Product')
    st.caption(f"Brand: {product.get('brand') or 'Unknown'} | Barcode: {product.get('barcode') or 'Unavailable'}")
    if product.get('image_url'):
        st.image(product['image_url'], width=180)
    display_nutrition(product, analysis)
    st.subheader('Ingredients')
    st.text(product.get('ingredients') or 'Ingredient information unavailable.')
    st.subheader('Allergen Information')
    allergens = analyzer.detect_allergens(product)
    if allergens:
        st.warning('Reported allergens: ' + ', '.join(allergens))
    else:
        st.info('No allergens reported or information unavailable. This does not establish allergen safety.')
    st.caption('Always check the physical product label, including cross-contact warnings.')
    st.divider()
    st.subheader('AI Nutrition Explanation')
    if st.button('Generate AI explanation and suggestions'):
        try:
            with st.spinner('Generating suggestions with Gemini...'):
                st.session_state.suggestions = MealSuggestionGenerator().generate_suggestions(product, analysis)
        except RuntimeError:
            st.warning('Gemini suggestions unavailable. Check configuration or try again later. You can still save this product.')
    suggestions = st.session_state.get('suggestions')
    if suggestions:
        st.text(suggestions['explanation'])
        left, right = st.columns(2)
        with left:
            st.subheader('Healthier Alternatives')
            for item in suggestions['alternatives']:
                st.text('• ' + item)
        with right:
            st.subheader('Recipe Suggestions')
            for item in suggestions['recipes']:
                st.text('• ' + item)
        st.caption('AI suggestions may contain allergens or errors. Check all ingredients before consumption.')
    st.divider()
    if st.button('Save to Food Log', type='primary'):
        try:
            if food_log.save_product(product):
                st.success('Product saved successfully!')
            else:
                st.error('Product could not be saved.')
        except (ValueError, RuntimeError, OSError) as error:
            st.error(str(error))


def analyzer_page():
    st.header('Food Label Analyzer')
    st.write('Search for a food product to understand its ingredients and nutritional information.')
    st.caption('Product data provided by Open Food Facts.')
    with st.form('search_form'):
        search_type = st.radio('Search by', ['Product Name', 'Barcode'], horizontal=True)
        query = st.text_input('Enter product name or barcode')
        submitted = st.form_submit_button('Analyze Product', type='primary')
    if submitted:
        for key in ('results', 'product_choice', 'active_index', 'suggestions'):
            st.session_state.pop(key, None)
        try:
            with st.spinner('Searching Open Food Facts...'):
                if search_type == 'Barcode':
                    product = api.search_by_barcode(query)
                    results = [product] if product else []
                else:
                    results = api.search_by_name(query)
            st.session_state.results = results
            if not results:
                st.warning('Product not found. Try another name or barcode.')
        except (ValueError, RuntimeError) as error:
            st.warning(str(error))
    results = st.session_state.get('results', [])
    if results:
        index = 0
        if len(results) > 1:
            index = st.selectbox('Select the matching product', range(len(results)),
                format_func=lambda i: f"{results[i]['name']} | {results[i].get('brand') or 'Unknown brand'} | {results[i].get('barcode') or 'No barcode'}", key='product_choice')
        if st.session_state.get('active_index') != index:
            st.session_state.pop('suggestions', None)
            st.session_state.active_index = index
        display_product(results[index])


def food_log_page():
    st.header('My Food Log')
    st.write('View your previously analyzed food products.')
    try:
        products = food_log.load_products()
        if not products:
            st.info('Your food log is currently empty.')
            return
        st.metric('Total Saved Products', len(products))
        for product in reversed(products):
            with st.expander(product.get('name') or 'Unknown Product'):
                st.write('Brand:', product.get('brand') or 'Unknown')
                st.write('Barcode:', product.get('barcode') or 'Unavailable')
                st.write('Saved at:', product.get('saved_at') or 'Unknown')
                display_nutrition(product, analyzer.analyze(product))
                st.text(product.get('ingredients') or 'Ingredients unavailable.')
    except (RuntimeError, OSError) as error:
        st.error(str(error))


st.sidebar.title('🥗 NutriLens')
st.sidebar.caption('Understand what you eat.')
page = st.sidebar.radio('Navigation', ['Food Analyzer', 'Food Log'])
st.sidebar.divider()
st.sidebar.caption('Food Label Analyzer | Python Group Project')
st.title('NutriLens')
st.caption('AI-Powered Food Label Analyzer')
if page == 'Food Analyzer':
    analyzer_page()
else:
    food_log_page()
st.divider()
st.caption('For educational purposes only. Not a substitute for professional nutritional advice.')
