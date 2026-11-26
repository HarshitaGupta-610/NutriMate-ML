from flask import Flask, request, jsonify
from flask_cors import CORS
import numpy as np
from sklearn.linear_model import LinearRegression

app = Flask(__name__)
CORS(app)

# --- Dummy Training Data ---
data = {
    "age": [18, 25, 30, 35, 40, 45, 50, 55],
    "height": [160, 165, 170, 175, 180, 160, 165, 170],
    "weight": [50, 60, 70, 80, 90, 55, 65, 75],
    "goal": [0, 1, 2, 0, 1, 2, 0, 1],  # 0 = lose, 1 = maintain, 2 = gain
    "diet": [0, 1, 2, 0, 1, 2, 0, 1],  # 0 = veg, 1 = non-veg, 2 = vegan
    "calories": [1500, 2000, 2500, 1600, 2100, 2600, 1700, 2200],
}

X = np.array([data["age"], data["height"], data["weight"], data["goal"], data["diet"]]).T
y = np.array(data["calories"])

# ✅ Train model for regression
model = LinearRegression()
model.fit(X, y)


@app.route("/")
def home():
    return "NutriMate ML Model Running ✅"


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()
        age = data.get("age", 25)
        height = data.get("height", 170)
        weight = data.get("weight", 65)
        goal = data.get("goal", 1)
        diet = data.get("diet", 1)

        features = np.array([[age, height, weight, goal, diet]])
        pred = model.predict(features)[0]

        # 🥗 Simple rule-based plan
        if diet == 0:
            meals = {
                "breakfast": "Poha with veggies and milk",
                "lunch": "Dal, rice, and salad",
                "dinner": "Roti, sabzi, and curd",
            }
        elif diet == 1:
            meals = {
                "breakfast": "Eggs and toast",
                "lunch": "Chicken, rice, and vegetables",
                "dinner": "Fish, salad, and brown rice",
            }
        else:
            meals = {
                "breakfast": "Oatmeal with fruits & nuts",
                "lunch": "Rice, veggies, and protein source",
                "dinner": "Soup, salad, and tofu",
            }

        return jsonify({
            "recommended_calories": round(pred, 2),
            "meals": meals
        })
    except Exception as e:
        print("❌ Error:", e)
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True)
