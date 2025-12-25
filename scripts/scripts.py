from google_play_scraper import reviews, Sort
import pandas as pd

# Fetch Zomato reviews
result, _ = reviews(
    'com.application.zomato',  # Zomato App ID
    lang='en',
    country='in',
    sort=Sort.NEWEST,
    count=350000
)

df = pd.DataFrame(result)

# Convert review timestamp
df["review_date"] = pd.to_datetime(df["at"])

# Filter recent reviews
df = df[df["review_date"] >= "2024-01-01"]

# Select required columns
final_df = pd.DataFrame({
    "review_date": df["review_date"],
    "review_description": df["content"],
    "rating": df["score"],
    "thumbsupcount": df["thumbsUpCount"]
})

# Save CSV
final_df.to_csv("zomato_reviews_2024_2025.csv", index=False)

print("✅ Zomato reviews scraped and saved successfully")
