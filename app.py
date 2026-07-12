import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open('loan_model.pkl', 'rb'))

st.title("Loan Approval Prediction")

person_age = st.number_input("Age", min_value=18, max_value=100, value=25)

person_gender = st.selectbox("Gender (0=Male, 1=Female)", [0, 1])

person_education = st.selectbox(
    "Education Level",
    [0, 1, 2, 3, 4]
)

person_income = st.number_input(
    "Annual Income",
    min_value=0,
    value=50000
)

person_emp_exp = st.number_input(
    "Employment Experience (Years)",
    min_value=0,
    value=2
)

home_options = {
    "Own House": 0,
    "Mortgage (Home Loan)": 1,
    "Rent": 2,
    "Other": 3
}

home_selected = st.selectbox(
    "Home Ownership",
    list(home_options.keys())
)

person_home_ownership = home_options[home_selected]

loan_amnt = st.number_input(
    "Loan Amount",
    min_value=0,
    value=10000
)

loan_intent_options = {
    "Debt Consolidation": 0,
    "Education": 1,
    "Home Improvement": 2,
    "Medical": 3,
    "Personal": 4,
    "Business / Venture": 5
}

loan_intent_selected = st.selectbox(
    "Loan Purpose",
    list(loan_intent_options.keys())
)

loan_intent = loan_intent_options[loan_intent_selected]

loan_int_rate = st.number_input(
    "Interest Rate",
    min_value=0.0,
    value=10.0
)

loan_percent_income = st.number_input(
    "Loan Percent Income",
    min_value=0.0,
    value=0.20
)

cb_person_cred_hist_length = st.number_input(
    "Credit History Length",
    min_value=0,
    value=5
)

credit_score = st.number_input(
    "Credit Score",
    min_value=300,
    max_value=900,
    value=700
)

previous_loan_defaults_on_file = st.selectbox(
    "Previous Loan Default",
    [0, 1]
)

if st.button("Predict"):

    features = np.array([[
        person_age,
        person_gender,
        person_education,
        person_income,
        person_emp_exp,
        person_home_ownership,
        loan_amnt,
        loan_intent,
        loan_int_rate,
        loan_percent_income,
        cb_person_cred_hist_length,
        credit_score,
        previous_loan_defaults_on_file
    ]])

    prediction = model.predict(features)

    if prediction[0] == 1:
        st.success("✅ Loan Approved")
    else:
        st.error("❌ Loan Rejected")