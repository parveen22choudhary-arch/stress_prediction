import streamlit as st
import numpy as np
import joblib

model = joblib.load("stress_model.pkl")

st.title("Stress Level Prediction")

anxiety = st.slider("Anxiety Level", 0, 30)
depression = st.slider("Depression", 0, 10)
sleep = st.slider("Sleep Quality", 0, 10)
academic = st.slider("Academic Performance", 0, 10)
peer = st.slider("Peer Pressure", 0, 10)
bullying = st.slider("Bullying", 0, 10)
self_esteem = st.slider("Self Esteem", 0, 30)
noise = st.slider("Noise Level", 0, 10)

if st.button("Predict"):
    input_data = np.array([[anxiety, depression, sleep,
                            academic, peer, bullying,
                            self_esteem, noise]])
    
    pred = model.predict(input_data)
    
    if pred[0] == 0:
        st.success("Low Stress 😌")
    elif pred[0] == 1:
        st.warning("Medium Stress 😐")
    else:
        st.error("High Stress 😰")