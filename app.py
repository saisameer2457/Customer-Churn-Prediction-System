import streamlit as st
import pandas as pd
import joblib
import os

from pipeline import full_preprocess

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

model = joblib.load(os.path.join(BASE_DIR, "models", "final_model.pkl"))
threshold = joblib.load(os.path.join(BASE_DIR, "models", "threshold.pkl"))

st.set_page_config(page_title="Customer Churn Prediction", layout="centered")

st.title("📊 Customer Churn Prediction")
st.write("Enter customer details to predict churn probability")

with st.form("input_form"):

    gender = st.selectbox("Gender", ["Male", "Female"])
    SeniorCitizen = st.selectbox("Senior Citizen", ["No", "Yes"])
    Partner = st.selectbox("Partner", ["Yes", "No"])
    Dependents = st.selectbox("Dependents", ["Yes", "No"])

    tenure = st.slider("Tenure (months)", 0, 72, 12)

    PhoneService = st.selectbox("Phone Service", ["Yes", "No"])
    MultipleLines = st.selectbox(
        "Multiple Lines", ["Yes", "No", "No phone service"])

    InternetService = st.selectbox(
        "Internet Service", ["DSL", "Fiber optic", "No"])

    OnlineSecurity = st.selectbox(
        "Online Security", ["Yes", "No", "No internet service"])
    OnlineBackup = st.selectbox(
        "Online Backup", ["Yes", "No", "No internet service"])
    DeviceProtection = st.selectbox(
        "Device Protection", ["Yes", "No", "No internet service"])
    TechSupport = st.selectbox(
        "Tech Support", ["Yes", "No", "No internet service"])

    StreamingTV = st.selectbox(
        "Streaming TV", ["Yes", "No", "No internet service"])
    StreamingMovies = st.selectbox(
        "Streaming Movies", ["Yes", "No", "No internet service"])

    Contract = st.selectbox(
        "Contract", ["Month-to-month", "One year", "Two year"])
    PaperlessBilling = st.selectbox("Paperless Billing", ["Yes", "No"])
    PaymentMethod = st.selectbox(
        "Payment Method",
        [
            "Electronic check",
            "Mailed check",
            "Bank transfer (automatic)",
            "Credit card (automatic)"
        ]
    )

    MonthlyCharges = st.number_input(
        "Monthly Charges", min_value=0.0, value=50.0)
    TotalCharges = st.number_input("Total Charges", min_value=0.0, value=500.0)

    submit = st.form_submit_button("Predict")

if submit:

    input_data = pd.DataFrame([{
        "gender": gender,
        "SeniorCitizen": 1 if SeniorCitizen == "Yes" else 0,
        "Partner": Partner,
        "Dependents": Dependents,
        "tenure": tenure,
        "PhoneService": PhoneService,
        "MultipleLines": MultipleLines,
        "InternetService": InternetService,
        "OnlineSecurity": OnlineSecurity,
        "OnlineBackup": OnlineBackup,
        "DeviceProtection": DeviceProtection,
        "TechSupport": TechSupport,
        "StreamingTV": StreamingTV,
        "StreamingMovies": StreamingMovies,
        "Contract": Contract,
        "PaperlessBilling": PaperlessBilling,
        "PaymentMethod": PaymentMethod,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges
    }])

    prob = model.predict_proba(input_data)[:, 1][0]
    pred = int(prob >= threshold)

    st.subheader("🔍 Prediction Result")

    st.write(f"**Churn Probability:** {prob:.2f}")

    if pred == 1:
        st.error("⚠️ Customer is likely to churn")
    else:
        st.success("✅ Customer is not likely to churn")

    if prob < 0.3:
        st.info("Risk Level: Low")
    elif prob < 0.6:
        st.warning("Risk Level: Medium")
    else:
        st.error("Risk Level: High")
