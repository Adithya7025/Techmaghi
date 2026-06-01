import streamlit as st
import pandas as pd
import pickle

# Load model and scaler
model = pickle.load(open('loan_model.pkl', 'rb'))
scaler = pickle.load(open('scaler.pkl', 'rb'))

st.title("Loan Approval Prediction")

# Input fields
age = st.number_input("Age", min_value=18)

gender = st.selectbox(
    "Gender",
    ["Male", "Female"]
)

education = st.selectbox(
    "Education",
    ["High School", "Bachelor", "Master", "Doctorate"]
)

income = st.number_input("Annual Income", min_value=0.0)

emp_exp = st.number_input(
    "Employment Experience (Years)",
    min_value=0
)

home = st.selectbox(
    "Home Ownership",
    ["RENT", "OWN", "MORTGAGE"]
)

loan_amount = st.number_input(
    "Loan Amount",
    min_value=0.0
)

loan_intent = st.selectbox(
    "Loan Purpose",
    [
        "EDUCATION",
        "MEDICAL",
        "PERSONAL",
        "VENTURE",
        "HOMEIMPROVEMENT",
        "DEBTCONSOLIDATION"
    ]
)

interest_rate = st.number_input(
    "Interest Rate",
    min_value=0.0
)

loan_percent_income = st.number_input(
    "Loan Percent Income",
    min_value=0.0
)

cred_hist = st.number_input(
    "Credit History Length",
    min_value=0.0
)

credit_score = st.number_input(
    "Credit Score",
    min_value=0
)

previous_default = st.selectbox(
    "Previous Default",
    ["No", "Yes"]
)

# Predict button
if st.button("Predict"):

    st.write("Inputs received successfully")

    st.write({
        "Age": age,
        "Gender": gender,
        "Education": education,
        "Income": income,
        "Employment Experience": emp_exp,
        "Home Ownership": home,
        "Loan Amount": loan_amount,
        "Loan Purpose": loan_intent,
        "Interest Rate": interest_rate,
        "Loan Percent Income": loan_percent_income,
        "Credit History Length": cred_hist,
        "Credit Score": credit_score,
        "Previous Default": previous_default
    })
