import pandas as pd
from sklearn.linear_model import LinearRegression
import joblib

# === Step 1: Create Sample Data ===
data = {
    "age": [18, 25, 30, 35, 40, 45, 50, 55],
    "height": [160, 165, 170, 175, 180, 160, 165, 170],
    "weight": [50, 60, 70, 80, 90, 55, 65, 75],
    "goal": [0, 1, 2, 0, 1, 2, 0, 1],  # 0 = lose, 1 = maintain, 2 = gain
    "diet": [0, 1, 2, 0, 1, 2, 0, 1],  # 0 = veg, 1 = non-veg, 2 = vegan
    "calories": [1500, 2000, 2500, 1600, 2100, 2600, 1700, 2200],
}

df = pd.DataFrame(data)

# === Step 2: Train Model ===
X = df[["age", "height", "weight", "goal", "diet"]]
y = df["calories"]

model = LinearRegression()
model.fit(X, y)

# === Step 3: Save Model ===
joblib.dump(model, "diet_model.pkl")

print("✅ Model trained and saved as diet_model.pkl!")
