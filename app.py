import streamlit as st
import pickle
import pandas as pd

# Load trained model
with open("advertising_sales_model.pkl", "rb") as f:
    model = pickle.load(f)

st.title("📊 Advertising Sales Prediction App")

st.write("Enter advertising budgets to predict sales")

# User inputs
tv = st.number_input("TV Advertising Budget", min_value=0.0, step=1.0)
radio = st.number_input("Radio Advertising Budget", min_value=0.0, step=1.0)
newspaper = st.number_input("Newspaper Advertising Budget", min_value=0.0, step=1.0)

# Prediction button
if st.button("Predict Sales"):
    input_data = pd.DataFrame({
        "TV": [tv],
        "Radio": [radio],
        "Newspaper": [newspaper]
    })

    prediction = model.predict(input_data)

    st.success(f"Predicted Sales: {prediction[0]:.2f}")
