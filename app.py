import streamlit as st
import numpy as np
import joblib

# Load model
model = joblib.load('D:\credit-scoring-app\credit_scoring_model.pkl')

st.set_page_config(
    page_title="Credit Scoring App",
    page_icon="💳",
    layout="centered"
)

st.title("💳 Credit Scoring Prediction App")
st.markdown("### Predict Customer Credit Risk Using Machine Learning")

st.divider()

# Inputs
person_age = st.number_input("Person Age", 18, 100)

person_income = st.number_input("Annual Income")

person_home_ownership = st.selectbox(
    "Home Ownership",
    ["RENT", "OWN", "MORTGAGE", "OTHER"]
)

person_emp_length = st.number_input("Employment Length (Years)")

loan_intent = st.selectbox(
    "Loan Intent",
    ["PERSONAL", "EDUCATION", "MEDICAL", "VENTURE", "HOMEIMPROVEMENT", "DEBTCONSOLIDATION"]
)

loan_grade = st.selectbox(
    "Loan Grade",
    ["A", "B", "C", "D", "E", "F", "G"]
)

loan_amnt = st.number_input("Loan Amount")

loan_int_rate = st.number_input("Interest Rate")

loan_percent_income = st.number_input("Loan Percent Income")

cb_person_default_on_file = st.selectbox(
    "Previous Default",
    ["Y", "N"]
)

cb_person_cred_hist_length = st.number_input("Credit History Length")

# Encoding manually
home_map = {
    "RENT": 3,
    "OWN": 2,
    "MORTGAGE": 0,
    "OTHER": 1
}

intent_map = {
    "PERSONAL": 4,
    "EDUCATION": 1,
    "MEDICAL": 3,
    "VENTURE": 5,
    "HOMEIMPROVEMENT": 2,
    "DEBTCONSOLIDATION": 0
}

grade_map = {
    "A": 0,
    "B": 1,
    "C": 2,
    "D": 3,
    "E": 4,
    "F": 5,
    "G": 6
}

default_map = {
    "N": 0,
    "Y": 1
}

if st.button("Predict Credit Risk"):

    input_data = np.array([[
        person_age,
        person_income,
        home_map[person_home_ownership],
        person_emp_length,
        intent_map[loan_intent],
        grade_map[loan_grade],
        loan_amnt,
        loan_int_rate,
        loan_percent_income,
        default_map[cb_person_default_on_file],
        cb_person_cred_hist_length
    ]])

    prediction = model.predict(input_data)

    st.divider()

    if prediction[0] == 1:
        st.error("⚠ High Credit Risk Customer")
    else:
        st.success("✅ Low Credit Risk Customer")