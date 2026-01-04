import streamlit as st
import pandas as pd
import numpy as np
import joblib
import json

# Constants
MODEL_PATH = "pakistan_model.pkl"
COLUMNS_PATH = "columns.json"

@st.cache_resource
def load_artifacts():
    try:
        model = joblib.load(MODEL_PATH)
        with open(COLUMNS_PATH, 'r') as f:
            columns = json.load(f)
        return model, columns
    except FileNotFoundError:
        return None, None

def main():
    st.set_page_config(page_title="Pakistan House Price Predictor", page_icon="🇵🇰")
    
    st.title("🇵🇰 Pakistan House Price Predictor")
    st.markdown("Predict the sale price of houses in major Pakistani cities (Lahore, Karachi, Islamabad, etc.).")

    model, model_columns = load_artifacts()

    if model is None or model_columns is None:
        st.error("Model artifacts not found. Please run the training script first.")
        st.info("Run: `python model_training.py`")
        return

    # Extract dynamic options from columns
    # Columns are one-hot encoded like "city_Lahore", "location_DHA", "property_type_House"
    
    cities = sorted([col.replace("city_", "") for col in model_columns if col.startswith("city_")])
    locations = sorted([col.replace("location_", "") for col in model_columns if col.startswith("location_")])
    property_types = sorted([col.replace("property_type_", "") for col in model_columns if col.startswith("property_type_")])
    
    # Sidebar Inputs
    st.sidebar.header("Property Details")
    
    # City
    city = st.sidebar.selectbox("City", cities if cities else ["Unknown"])
    
    # Location
    # Ideally filter location by city but we don't have that mapping easily available from just columns.
    # We will just show all locations or a search box. 
    location = st.sidebar.selectbox("Location (Sector/Area)", locations if locations else ["Other"])
    
    # Property Type
    p_type = st.sidebar.selectbox("Property Type", property_types if property_types else ["House"])
    
    # Quantitative Inputs
    col1, col2 = st.sidebar.columns(2)
    with col1:
        bedrooms = st.number_input("Bedrooms", min_value=1, max_value=20, value=3)
    with col2:
        baths = st.number_input("Baths", min_value=1, max_value=15, value=2)
    
    # Area
    area_unit = st.sidebar.radio("Area Unit", ["Marla", "Sq. Feet", "Kanal"])
    area_input = st.sidebar.number_input(f"Area in {area_unit}", min_value=1.0, value=5.0 if area_unit != "Sq. Feet" else 1500.0)
    
    # Convert to SqFt for model
    if area_unit == "Marla":
        area_sqft = area_input * 225.0
    elif area_unit == "Kanal":
        area_sqft = area_input * 20 * 225.0
    else:
        area_sqft = area_input

    # Predict
    if st.button("Predict Price", type="primary"):
        input_data = {
            'bedrooms': [bedrooms],
            'baths': [baths],
            'Area_SqFt': [area_sqft],
            f'city_{city}': [1],
            f'location_{location}': [1],
            f'property_type_{p_type}': [1]
        }
        
        input_df = pd.DataFrame(input_data)
        
        # Realign with model columns (fill 0)
        final_df = input_df.reindex(columns=model_columns, fill_value=0)
        
        prediction = model.predict(final_df)[0]
        
        # Display Logic (Crore / Lakh)
        if prediction >= 10000000:
            formatted_price = f"{prediction/10000000:.2f} Crore"
        elif prediction >= 100000:
            formatted_price = f"{prediction/100000:.2f} Lakh"
        else:
            formatted_price = f"{prediction:,.0f} PKR"
            
        st.success(f"**Estimated Price:** {formatted_price}")
        st.caption(f"Details: {bedrooms} Bed, {baths} Bath, {area_input} {area_unit} in {location}, {city}")

if __name__ == "__main__":
    main()
