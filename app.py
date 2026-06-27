import streamlit as st
import pandas as pd
import joblib

# Load Model
model = joblib.load("real_estate_random_forest_model.pkl")

st.set_page_config(page_title="Real Estate Price Estimator", page_icon="🏠")

st.title("Real Estate Price Estimation")
st.write("Enter the property details below.")

# User Inputs
longitude = st.number_input("Longitude", value=-122.23)
latitude = st.number_input("Latitude", value=37.88)
housing_median_age = st.number_input("Housing Median Age", value=41)
total_rooms = st.number_input("Total Rooms", value=880)
total_bedrooms = st.number_input("Total Bedrooms", value=129)
population = st.number_input("Population", value=322)
households = st.number_input("Households", value=126)
median_income = st.number_input("Median Income", value=8.3252)

ocean = st.selectbox(
    "Ocean Proximity",
    ["INLAND", "ISLAND", "NEAR BAY", "NEAR OCEAN"]
)

# One-Hot Encoding
data = {
    "longitude": longitude,
    "latitude": latitude,
    "housing_median_age": housing_median_age,
    "total_rooms": total_rooms,
    "total_bedrooms": total_bedrooms,
    "population": population,
    "households": households,
    "median_income": median_income,
    "ocean_proximity_INLAND": 0,
    "ocean_proximity_ISLAND": 0,
    "ocean_proximity_NEAR BAY": 0,
    "ocean_proximity_NEAR OCEAN": 0,
}

if ocean == "INLAND":
    data["ocean_proximity_INLAND"] = 1
elif ocean == "ISLAND":
    data["ocean_proximity_ISLAND"] = 1
elif ocean == "NEAR BAY":
    data["ocean_proximity_NEAR BAY"] = 1
elif ocean == "NEAR OCEAN":
    data["ocean_proximity_NEAR OCEAN"] = 1

input_data = pd.DataFrame([data])

# Prediction
if st.button("Predict Price"):
    prediction = model.predict(input_data)

    st.success(f"Estimated House Price: ${round(prediction[0],2):,.2f}")