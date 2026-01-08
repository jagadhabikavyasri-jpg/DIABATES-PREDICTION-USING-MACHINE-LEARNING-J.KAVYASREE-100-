import streamlit as st
import numpy as np
import pickle

# Load trained model
model = pickle.load(open("diabetes_model.pkl", "rb"))

st.set_page_config(page_title="Diabetes Prediction", page_icon="🩺")

st.title("🩺 Diabetes Prediction System")
st.write("Enter patient details to predict diabetes")

# User Inputs
pregnancies = st.number_input("Pregnancies", min_value=0, max_value=20)
glucose = st.number_input("Glucose Level", min_value=0)
bp = st.number_input("Blood Pressure", min_value=0)
skin = st.number_input("Skin Thickness", min_value=0)
insulin = st.number_input("Insulin Level", min_value=0)
bmi = st.number_input("BMI", min_value=0.0)
dpf = st.number_input("Diabetes Pedigree Function", min_value=0.0)
age = st.number_input("Age", min_value=1)

# Prediction Button
if st.button("Predict"):
    input_data = np.array([[pregnancies, glucose, bp, skin,
                             insulin, bmi, dpf, age]])
    
    prediction = model.predict(input_data)

    if prediction[0] == 1:
        st.error("⚠️ The person is likely DIABETIC")
    else:
        st.success("✅ The person is NOT DIABETIC")
