import streamlit as st
import requests

st.title("💳 FINANCIAL FRAUD DETECTION APP")

st.write("Enter transaction information below")

# User inputs
amount = st.number_input("Amount")
oldbalanceOrg = st.number_input("Old Balance Origin")
newbalanceOrig = st.number_input("New Balance Origin")
oldbalanceDest = st.number_input("Old Balance Destination")
newbalanceDest = st.number_input("New Balance Destination")

# Prediction button
if st.button("Predict"):

    data = {
        "amount": amount,
        "oldbalanceOrg": oldbalanceOrg,
        "newbalanceOrig": newbalanceOrig,
        "oldbalanceDest": oldbalanceDest,
        "newbalanceDest": newbalanceDest
    }

    response = requests.post(
        "http://127.0.0.1:8000/predict",
        json=data
    )

    result = response.json()

    st.write("### Prediction Result")

    st.write("Fraud Model Output:", result["fraud"])
    st.write("Anomaly Detected:", result["anomaly"])

    # FINAL DECISION LOGIC
    if result["anomaly"] or result["fraud"] == 1:
        st.error("⚠️ FRAUD DETECTED")
    else:
        st.success("✅ LEGITIMATE TRANSACTION")