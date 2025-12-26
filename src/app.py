import streamlit as st
import joblib
import os
import pandas as pd

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "student_risk_model.pkl")

# ---------------- LOAD MODEL ----------------
model = joblib.load(MODEL_PATH)

# ---------------- UI ----------------
st.set_page_config(page_title="Student Risk Prediction", layout="centered")

st.title("Student Risk Prediction")
st.write("Enter student academic details to predict risk")

# ---- Inputs (ONLY model features) ----
G1 = st.number_input("G1 Score (0–20)", min_value=0, max_value=20, value=10)
G2 = st.number_input("G2 Score (0–20)", min_value=0, max_value=20, value=10)
absences = st.number_input("Absences", min_value=0, max_value=100, value=5)
studytime = st.selectbox("Study Time (1 = low, 4 = high)", [1, 2, 3, 4])
failures = st.selectbox("Past Failures", [0, 1, 2, 3, 4])

# ---- Predict ----
if st.button("Predict Risk"):
    input_df = pd.DataFrame([{
        "G1": G1,
        "G2": G2,
        "absences": absences,
        "studytime": studytime,
        "failures": failures
    }])

    prediction = model.predict(input_df)[0]

    if prediction == 1:
        st.error("Student is AT RISK (Final grade < 10)")
    else:
        st.success("Student is NOT at risk")
