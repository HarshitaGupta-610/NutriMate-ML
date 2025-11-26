🥗 NutriMate ML – Backend (Flask + Machine Learning)
This repository contains the Machine Learning backend for the NutriMate Diet Recommendation App.
It includes the ML model training code, API creation using Flask, and deployment configuration.

 Live Backend
API: https://nutrimate-ml-1.onrender.com/
(Prediction endpoint: /predict)

About the Project
NutriMate ML is a lightweight backend built during a Summer Internship at IGDTUW.
It uses a simple Linear Regression model trained on a sample dataset to predict diet goals (Lose / Maintain / Gain) based on user input data.

Tech Stack
Python
Flask
NumPy
Pandas
Scikit-Learn
Joblib

 Files in This Repo
train_model.py – code to create and train the ML model
diet_model.pkl – saved model file
app.py – Flask API to handle POST requests
requirements.txt – backend dependencies
Procfile – Render deployment file

 How It Works

Model is trained using train_model.py (NumPy & Pandas).
The trained model is saved as diet_model.pkl.
Flask loads this model in app.py.
API receives JSON input → returns prediction as JSON.

Flask loads this model in app.py.

API receives JSON input → returns prediction as JSON.
