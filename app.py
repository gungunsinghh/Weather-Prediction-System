import streamlit as st
import joblib
import numpy as np

model = joblib.load("model.pkl")

st.title("Weather Prediction System")

humidity = st.slider("Humidity", 0, 100)
wind = st.slider("Wind Speed", 0, 50)
rain = st.slider("Rainfall", 0, 20)
cloud = st.slider("Cloud", 0, 10)

input_data = np.array([[humidity, wind, rain, cloud]])

prediction = model.predict(input_data)

st.write("Predicted Temperature:", prediction[0])