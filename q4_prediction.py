
import pandas as pd
from sklearn.linear_model import LinearRegression

# Sample quarterly revenue data (₹ crore)
data = {
    "Company": ["Infosys", "Reliance", "HDFC Bank",
                "ITC", "ONGC", "L&T"],

    "Q1": [37000, 250000, 19000, 18000, 35000, 37000],
    "Q2": [38000, 254623, 20364, 19000, 37000, 35115],
    "Q3": [40000, 260000, 21000, 20000, 38000, 37902],

    # Historical Q4 values for training
    "Q4": [41000, 270000, 22000, 21000, 40000, 39000]
}

df = pd.DataFrame(data)

# Features and target
X = df[["Q1", "Q2", "Q3"]]
y = df["Q4"]

# Train model
model = LinearRegression()
model.fit(X, y)

# Predict Q4
df["Predicted_Q4"] = model.predict(X)

print("Q4 Revenue Prediction")
print(df[["Company", "Predicted_Q4"]].round(2))

# Predict for a new company
new_company = [[42000, 43000, 44000]]

prediction = model.predict(new_company)

print("\nNew Company Q4 Prediction:", round(prediction[0], 2))
