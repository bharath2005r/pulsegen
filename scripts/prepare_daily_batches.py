import pandas as pd
import os
import json

# Load Zomato CSV
df = pd.read_csv("data/zomato_reviews_2024_2025.csv")

# Rename columns if needed (safe handling)
df = df.rename(columns={
    "review_text": "review_description",
    "review": "review_description",
    "date": "review_date"
})

# Drop missing reviews
df = df.dropna(subset=['review_description'])
df['review_description'] = df['review_description'].astype(str)

# Convert and sort date
df['review_date'] = pd.to_datetime(df['review_date'])
df = df.sort_values('review_date')

# Limit to 20 reviews per day (scope control)
df_30 = df.groupby(df['review_date'].dt.date).head(20)
df_30['date_only'] = df_30['review_date'].dt.date

# Create output folder
os.makedirs("data/daily_batches", exist_ok=True)

# Create daily batch JSON files
for date, group in df_30.groupby('date_only'):
    daily_data = {
        "date": str(date),
        "reviews": group['review_description'].tolist()
    }

    with open(f"data/daily_batches/{date}.json", "w", encoding="utf-8") as f:
        json.dump(daily_data, f, indent=2)

print("✅ Zomato daily batch JSON files created successfully")
