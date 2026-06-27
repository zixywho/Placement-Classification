import streamlit as st
import pandas as pd
import pickle

# Load model
model = pickle.load(open('model.pkl', 'rb'))

st.title("🎓 College Placement Predictor")

iq = st.number_input("IQ", min_value=60, max_value=150, value=100)

cgpa = st.number_input(
    "CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.5
)


communication = st.slider(
    "Communication Skills",
    1,
    10,
    5
)

projects = st.slider(
    "Projects Completed",
    0,
    5,
    2
)

if st.button("Predict"):


    input_df = pd.DataFrame({
        "IQ":[iq],
        "CGPA":[cgpa],
        "Communication_Skills":[communication],
        "Projects_Completed":[projects]
    })

    prediction = model.predict(input_df)[0]
    probability = model.predict_proba(input_df)[0][1]

    if prediction == 1:
        st.success("🎉 Student is likely to be Placed!")
    else:
        st.error("❌ Student is unlikely to be Placed.")

    st.write(f"Placement Probability: **{probability:.2%}**")