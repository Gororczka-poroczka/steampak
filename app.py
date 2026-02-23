import streamlit as st
import pandas as pd
import joblib
import numpy as np

# Load the trained model
model = joblib.load('steam_model.pkl')

# Setup the user interface
st.title("🎮 Steam Hit Predictor")
st.write("Predict the success of your game based on its genre and price!")

# Input fields for the user
price = st.number_input("Price ($)", value=14.99)
genre = st.text_input("Genres (comma-separated)", "Action, Indie")

# Prediction logic when the button is clicked
if st.button("🚀 Calculate Prediction"):
    # Create a DataFrame with the exact same columns used during training
    input_df = pd.DataFrame({
        'Price': [price], 
        'Required age': [0],
        'Windows': [True], 
        'Mac': [False], 
        'Linux': [False],
        'Developers': ['Dev'], 
        'Publishers': ['Pub'], 
        'Genres': [genre], 
        'Categories': ['Single-player'], 
        'Tags': [genre]
    })
    
    # Make a prediction (the model outputs a log-transformed value)
    pred_log = model.predict(input_df)
    
    # Convert the prediction back from log scale to actual review count
    result = int(np.expm1(pred_log)[0])
    
    # Display the result
    st.header(f"Prediction: {result} reviews")
    
    # Add some fun feedback based on the result
    if result > 1000:
        st.balloons()
        st.success("🔥 Wow! Looks like a potential hit!")
    else:
        st.info("Solid niche project. You'll definitely find your audience.")