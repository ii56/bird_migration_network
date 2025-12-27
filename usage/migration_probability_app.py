import tkinter as tk
from tkinter import ttk
import pandas as pd
import numpy as np
import math
import os
import joblib

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
MODEL_PATH = os.path.join(BASE_DIR, "..", "models", "gradient_boosting_pathA.pkl")

model = joblib.load(MODEL_PATH)


# Continent mapping
CONTINENT_MAP = {
    "North America": 1,
    "South America": 2,
    "Europe": 3,
    "Africa": 4,
    "Asia": 5,
    "Oceania": 6
}

SEASON_MONTHS = {
    "Spring": (3, 5),
    "Summer": (6, 8),
    "Autumn": (9, 11),
    "Winter": (12, 2)
}

def predict_probability(start_month, end_month, continent_code):
    duration = end_month - start_month
    if duration < 0:
        duration += 12

    data = pd.DataFrame({
        "Migration start month": [start_month],
        "Migration end month": [end_month],
        "migration_duration_months": [duration],
        "start_month_sin": [math.sin(2 * math.pi * start_month / 12)],
        "start_month_cos": [math.cos(2 * math.pi * start_month / 12)],
        "Continents (1 = North America, 2 = South America, 3 = Europe, 4 = Africa, 5 = Asia, 6 = Oceania)": [continent_code]
    })

    prob = model.predict_proba(data)[0][1]
    return prob

def on_predict():
    season = season_var.get()
    continent = continent_var.get()

    start_month = int(start_month_var.get())
    end_month = int(end_month_var.get())

    continent_code = CONTINENT_MAP[continent]

    prob = predict_probability(start_month, end_month, continent_code)

    if prob < 0.3:
        level = "Low"
    elif prob < 0.7:
        level = "Moderate"
    else:
        level = "High"

    result_label.config(
        text=f"Migration Probability: {prob:.2f} ({level} likelihood)"
    )

#UI SETUP
root = tk.Tk()
root.title("Bird Migration Probability Estimator")
root.geometry("420x350")

ttk.Label(root, text="Bird Migration Probability Estimator", font=("Arial", 14, "bold")).pack(pady=10)

# Season
season_var = tk.StringVar(value="Spring")
ttk.Label(root, text="Season").pack()
season_menu = ttk.Combobox(root, textvariable=season_var, values=list(SEASON_MONTHS.keys()), state="readonly")
season_menu.pack()

# Start month
start_month_var = tk.StringVar(value="3")
ttk.Label(root, text="Start Month (1–12)").pack()
ttk.Entry(root, textvariable=start_month_var).pack()

# End month
end_month_var = tk.StringVar(value="5")
ttk.Label(root, text="End Month (1–12)").pack()
ttk.Entry(root, textvariable=end_month_var).pack()

# Continent
continent_var = tk.StringVar(value="Europe")
ttk.Label(root, text="Continent").pack()
continent_menu = ttk.Combobox(
    root,
    textvariable=continent_var,
    values=list(CONTINENT_MAP.keys()),
    state="readonly"
)
continent_menu.pack()

# Predict button
ttk.Button(root, text="Predict Migration Probability", command=on_predict).pack(pady=15)

# Result
result_label = ttk.Label(root, text="", font=("Arial", 11))
result_label.pack(pady=10)

root.mainloop()
