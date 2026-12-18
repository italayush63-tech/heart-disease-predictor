import streamlit as st, pandas as pd, joblib

model = joblib.load("model.pkl")
scaler = joblib.load("scaler.pkl")
cols = joblib.load("columns.pkl")

st.title("Heart Disease Predictor")

age = st.number_input("Age", 1, 100, 40)
sex = st.selectbox("Sex", ["M", "F"])
cp = st.selectbox("Chest Pain", ["ATA", "NAP", "ASY", "TA"])
bp = st.number_input("Resting BP", 0, 250, 120)
chol = st.number_input("Cholesterol", 0, 700, 200)
fbs = st.selectbox("Fasting BS > 120", [0, 1])
ecg = st.selectbox("Resting ECG", ["Normal", "ST", "LVH"])
hr = st.number_input("Max HR", 40, 220, 150)
ang = st.selectbox("Exercise Angina", ["N", "Y"])
old = st.number_input("Oldpeak", -3.0, 7.0, 0.0)
slope = st.selectbox("ST Slope", ["Up", "Flat", "Down"])

if st.button("Predict"):
    df = pd.DataFrame([{
        "Age": age, "Sex": sex, "ChestPainType": cp, "RestingBP": bp,
        "Cholesterol": chol, "FastingBS": fbs, "RestingECG": ecg,
        "MaxHR": hr, "ExerciseAngina": ang, "Oldpeak": old, "ST_Slope": slope}])
    df = pd.get_dummies(df)
    df = df.reindex(columns=cols, fill_value=0)
    pred = model.predict(scaler.transform(df))[0]
    if pred == 1:
        st.error("High risk of heart disease")
    else:
        st.success("Low risk")