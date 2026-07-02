import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# 1. Load Data
df = pd.read_csv("Nat_Gas.csv")
df["Dates"] = pd.to_datetime(df["Dates"], format="%m/%d/%y")
df["Prices"] = df["Prices"].astype(float)
df = df.sort_values("Dates").reset_index(drop=True)
reference_date = df["Dates"].min()


# 2. Train Model
def date_to_features(date_series, ref_date):
    days = (date_series - ref_date).dt.days.values
    t = days / 365.25
    return np.column_stack((t, np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)))


X = date_to_features(df["Dates"], reference_date)
y = df["Prices"].values
model = LinearRegression().fit(X, y)


# 3. Predict Function
def estimate_gas_price(input_date_str):
    try:
        target_date = pd.to_datetime(input_date_str)
        days = (target_date - reference_date).days
        t = days / 365.25
        X_pred = np.array([[t, np.sin(2 * np.pi * t), np.cos(2 * np.pi * t)]])
        return round(model.predict(X_pred)[0], 2)
    except:
        return None


# 4. THE INTERACTIVE LOOP (This keeps it asking for inputs!)
print("\n==================================================")
print("     NATURAL GAS INTERACTIVE PRICING TOOL       ")
print("==================================================")
print("Type a date to estimate its price (Format: YYYY-MM-DD)")
print("Type 'exit' to close the program.")
print("--------------------------------------------------")

while True:
    # This line forces Python to stop and wait for you!
    user_date = input("\nEnter a date (e.g., 2025-06-20): ").strip()

    # Check if the user wants to close the project
    if user_date.lower() == "exit":
        print("Closing the application. Goodbye!")
        break

    # Calculate the output using your input
    predicted_price = estimate_gas_price(user_date)

    if predicted_price is None:
        print("❌ Error: Please check your date format (YYYY-MM-DD).")
    else:
        print(f"💰 Estimated Price for {user_date}: ${predicted_price}")