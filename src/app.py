import streamlit as st
import joblib
import pandas as pd

# 🔥 Load files
model = joblib.load("model.pkl")
threshold = joblib.load("threshold.pkl")
columns = joblib.load("columns.pkl")
scaler = joblib.load("scaler.pkl")

# 🎨 UI Setup
st.set_page_config(page_title="Churn Prediction", page_icon="📊")

st.title("📊 Customer Churn Prediction App")
st.markdown("### 🔍 Predict whether a customer will churn or stay")

st.write("Enter customer details:")

# 🔹 Layout
col1, col2 = st.columns(2)

with col1:
    tenure = st.number_input("Tenure (months)", 0, 100, value=10)
    MonthlyCharges = st.number_input("Monthly Charges", 0.0, 10000.0, value=50.0)
    TotalCharges = st.number_input("Total Charges", 0.0, 100000.0, value=500.0)

with col2:
    Contract = st.selectbox("Contract Type", ["Month-to-month", "One year", "Two year"])
    PaymentMethod = st.selectbox(
        "Payment Method",
        ["Electronic check", "Mailed check", "Bank transfer (automatic)", "Credit card (automatic)"]
    )
    OnlineSecurity = st.selectbox("Online Security", ["Yes", "No"])
    TechSupport = st.selectbox("Tech Support", ["Yes", "No"])

# 🚀 Predict button
if st.button("🚀 Predict Churn"):

    # 🔥 Create input dictionary
    user_input = {
        "tenure": tenure,
        "MonthlyCharges": MonthlyCharges,
        "TotalCharges": TotalCharges,

        # One-hot encoding
        "Contract_One year": 1 if Contract == "One year" else 0,
        "Contract_Two year": 1 if Contract == "Two year" else 0,

        "PaymentMethod_Electronic check": 1 if PaymentMethod == "Electronic check" else 0,
        "PaymentMethod_Mailed check": 1 if PaymentMethod == "Mailed check" else 0,
        "PaymentMethod_Bank transfer (automatic)": 1 if PaymentMethod == "Bank transfer (automatic)" else 0,
        "PaymentMethod_Credit card (automatic)": 1 if PaymentMethod == "Credit card (automatic)" else 0,

        "OnlineSecurity_Yes": 1 if OnlineSecurity == "Yes" else 0,
        "TechSupport_Yes": 1 if TechSupport == "Yes" else 0
    }

    # 🔥 Convert to DataFrame
    input_data = pd.DataFrame([user_input])

    # 🔥 Match training columns
    input_data = input_data.reindex(columns=columns, fill_value=0)

    # 🔥 APPLY SCALER (MOST IMPORTANT 🔥)
    input_data_scaled = scaler.transform(input_data)

    # 🔥 Prediction
    prob = model.predict_proba(input_data_scaled)[0][1]
    prediction = 1 if prob > threshold else 0

    # 🎯 Output
    st.markdown("### 🎯 Prediction Result")

    st.metric("Churn Probability", f"{prob:.2f}")

    if prediction == 1:
        st.error(f"⚠️ High Risk: Customer will CHURN")
    else:
        st.success(f"✅ Low Risk: Customer will STAY")

    # 📊 Progress bar
    st.progress(float(prob))