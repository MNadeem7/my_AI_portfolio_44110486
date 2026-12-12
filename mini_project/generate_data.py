
import csv
import random
import os
from datetime import date, timedelta

# Make the dataset repeatable
random.seed(42)

# Create the data folder if it does not exist
os.makedirs("data", exist_ok=True)

# Required CSV columns
columns = [
    "date",
    "exercise",
    "sets",
    "reps",
    "weight_kg",
    "duration_min",
    "effort"
]

# Exercise categories
strength_exercises = [
    "Squat",
    "Bench Press",
    "Deadlift",
    "Lat Pulldown",
    "Shoulder Press",
    "Bicep Curl",
    "Push-up"
]

cardio_exercises = [
    "Running",
    "Cycling",
    "Walking"
]

records = []

start_date = date(2026, 9, 1)

# Generate exactly 100 workout records
for i in range(100):

    workout_date = start_date + timedelta(
        days=random.randint(0, 89)
    )

    exercise_type = random.choice(
        ["strength", "cardio"]
    )

    if exercise_type == "strength":

        exercise = random.choice(strength_exercises)

        sets = random.randint(2, 5)
        reps = random.randint(6, 15)

        if exercise == "Push-up":
            weight = 0
        else:
            weight = random.choice(
                [5, 10, 15, 20, 25, 30, 40, 50, 60, 70]
            )

        duration = 0

    else:

        exercise = random.choice(cardio_exercises)

        sets = 0
        reps = 0
        weight = 0
        duration = random.randint(15, 60)

    effort = random.randint(4, 9)

    records.append({
        "date": workout_date.strftime("%Y-%m-%d"),
        "exercise": exercise,
        "sets": sets,
        "reps": reps,
        "weight_kg": weight,
        "duration_min": duration,
        "effort": effort
    })

# Save the records as a CSV file
file_path = "data/workout_log.csv"

with open(file_path, "w", newline="", encoding="utf-8") as file:

    writer = csv.DictWriter(file, fieldnames=columns)

    writer.writeheader()
    writer.writerows(records)

print("Success! Dataset created.")
print("File: data/workout_log.csv")
print("Total records:", len(records))
print("Total columns:", len(columns))

# Validate the generated dataset using Pandas
import pandas as pd

df = pd.read_csv("data/workout_log.csv")

print("\n--- DATASET VALIDATION ---")
print("Number of rows:", len(df))
print("Column names:", list(df.columns))
print("Missing values:", df.isnull().sum().sum())

print("\nFirst 5 records:")
print(df.head())
