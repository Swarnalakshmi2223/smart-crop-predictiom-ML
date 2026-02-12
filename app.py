import streamlit as st
import joblib
import numpy as np

# Load model and label encoders
model = joblib.load("crop_price_predictor.pkl")

# Optionally recreate encoders (must match training)
crop_dict = {'Onion': 0, 'Tomato': 1, 'Maize': 2,'Rice':3,'Potato':4,'Wheat':5}
location_dict = {'Chennai': 0, 'Erode': 1, 'Trichy': 2,'Madurai':3,'Salem':4,'Coimbatore':5}

# UI
st.title("🌾 Smart Market Crop Price Predictor")
st.write("Predict the price of crops based on market demand and volume.")

# Inputs
crop = st.selectbox("Crop", list(crop_dict.keys()))
location = st.selectbox("Market Location", list(location_dict.keys()))
volume = st.number_input("Volume (tons)", min_value=1.0, step=1.0)
demand = st.number_input("Demand Score", min_value=0.0, max_value=100.0)

# Predict button
if st.button("Predict Price"):
    crop_encoded = crop_dict[crop]
    location_encoded = location_dict[location]

    input_data = np.array([[crop_encoded, location_encoded, volume, demand]])
    prediction = model.predict(input_data)[0]

    st.success(f"📈 Estimated Price: ₹{prediction:.2f} per kg")
