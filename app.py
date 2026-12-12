import streamlit as st
import joblib
import pandas as pd

# Load trained model
model = joblib.load("model.pkl")

# Title
st.title("💰 Salary Prediction App")

st.write("Enter the Years of Experience to predict the salary.")

# User Input
experience = st.number_input(
    "Years of Experience",
    min_value=0.0,
    max_value=50.0,
    value=1.0,
    step=0.1
)

# Predict Button
if st.button("Predict Salary"):

    # Convert input into DataFrame
    input_data = pd.DataFrame({
        "YearsExperience": [experience]
    })

    # Prediction
    prediction = model.predict(input_data)

    # Display Result
    st.success(f"Predicted Salary: ${prediction[0]:,.2f}")