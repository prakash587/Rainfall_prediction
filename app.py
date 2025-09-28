import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("rainfall_prediction_model.pkl", "rb") as file:
    model_data = pickle.load(file)

model = model_data["model"]
feature_names = model_data["feature_names"]

st.title("🌧️ Rainfall Prediction App")
st.write("Enter weather conditions to predict if it will rain or not.")

# Define feature ranges (adjust ranges as per your dataset)
feature_ranges = {
    "pressure": (900, 1100),        # hPa
    "dewpoint": (-20, 30),          # °C
    "humidity": (0, 100),           # %
    "cloud": (0, 100),              # %
    "sunshine": (0, 15),            # hours
    "winddirection": (0, 360),      # degrees
    "windspeed": (0, 100)           # km/h
}

# Collect user input with validation
user_inputs = {}
valid_input = True

for feature in feature_names:
    min_val, max_val = feature_ranges.get(feature, (0, 1000))
    value = st.number_input(f"{feature} ({min_val} - {max_val})", value=float(min_val))
    if value < min_val or value > max_val:
        st.error(f"⚠️ Please enter {feature} between {min_val} and {max_val}.")
        valid_input = False
    user_inputs[feature] = value

# Convert to DataFrame
input_df = pd.DataFrame([user_inputs])

# Prediction only if inputs are valid
if st.button("Predict"):
    if valid_input:
        prediction = model.predict(input_df)
        result = "🌧️ Rainfall" if prediction[0] == 1 else "☀️ No Rainfall"
        st.success(f"Prediction: {result}")
    else:
        st.warning("Please correct the input values before predicting.")
