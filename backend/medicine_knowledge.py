import pandas as pd
from fuzzywuzzy import process

# Load the CSV
df = pd.read_csv("medicine_knowledge.csv")

# Get input from user
medicine_name = input("Enter medicine name: ").strip().lower()

# Fuzzy match input with medicine list
choices = df['medicine'].str.lower().tolist()
best_match, score = process.extractOne(medicine_name, choices)

# If match is good enough, show data
if score >= 80:
    row = df[df['medicine'].str.lower() == best_match]
    print(f"✅ Closest match found: {best_match} (Score: {score})")
    print("✅ Merits:", row['merits'].values[0])
    print("⚠️ Demerits:", row['demerits'].values[0])
else:
    print("❌ Medicine not found in database")
