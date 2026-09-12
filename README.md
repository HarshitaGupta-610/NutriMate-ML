<img width="1226" height="1283" alt="image" src="https://github.com/user-attachments/assets/39d3fdee-6f8e-47cf-9604-bcdf80e6383c" />
# 🥗 NutriMate ML – Backend

This repository contains the **Machine Learning backend** for the **NutriMate Diet Recommendation Web Application**.

It includes the ML model training code, model serialization using Joblib, and a Flask REST API that receives user health and dietary information and returns a recommended daily calorie prediction along with diet-specific meal suggestions.

## 🚀 Live Backend

**Backend API:** https://nutrimate-ml-1.onrender.com/

**Prediction Endpoint:** `/predict`

---

## 📌 About the Project

NutriMate ML is a lightweight Machine Learning backend developed during a **Summer Internship at IGDTUW**.

The backend uses a **Linear Regression** model to predict the user's recommended daily calorie requirement based on:

- Age
- Height
- Weight
- Fitness Goal
- Diet Type

The predicted calorie requirement is returned through a Flask REST API in **JSON format**. The backend also provides simple rule-based meal recommendations according to the selected diet type.

> **Note:** The current model is a prototype trained on a small sample dataset and is intended to demonstrate the complete ML and API integration workflow rather than provide clinically accurate nutritional advice.

---

## 🛠️ Tech Stack

- **Python** – ML and backend development
- **Flask** – REST API development
- **NumPy** – Numerical data processing
- **Pandas** – Dataset handling and preprocessing
- **Scikit-Learn** – Linear Regression model
- **Joblib** – Saving and loading the trained ML model
- **JSON** – Data exchange between frontend and backend
- **Flask-CORS** – Cross-origin communication
- **Render** – Backend deployment

---

## 📂 Project Structure

```text
NutriMate-ML/
│
├── train_model.py       # Train and save the ML model
├── diet_model.pkl       # Serialized trained model
├── app.py               # Flask REST API
├── requirements.txt     # Python dependencies
├── Procfile             # Render deployment configuration
└── README.md            # Project documentation
