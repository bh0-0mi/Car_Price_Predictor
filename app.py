import streamlit as st
import pickle
import pandas as pd

# Load model
pipe = pickle.load(open("model/LinearRegressionModel.pkl", "rb"))

st.title("🚗 Car Price Predictor App")

st.write("Enter the car details below to predict its market price:")

# Input fields
name = st.text_input("Car Name (Example: Maruti Swift, Hyundai i20)")
company = st.text_input("Company (Example: Maruti, Hyundai, Honda)")
year = st.number_input("Manufacturing Year", min_value=1990, max_value=2025, step=1)
kms = st.number_input("Kilometers Driven", min_value=0, step=100)
fuel = st.selectbox("Fuel Type", ["Petrol", "Diesel", "CNG", "LPG"])

# Predict button
if st.button("Predict Price"):
    inp = pd.DataFrame({
        'name': [name],
        'company': [company],
        'year': [year],
        'kms_driven': [kms],
        'fuel_type': [fuel]
    })

    result = pipe.predict(inp)[0]

    st.success(f"Predicted Price: ₹{int(result):,}")
