
from apify_client import ApifyClient
import json
import pandas as pd   

import os

apify_client = ApifyClient(os.getenv("APIFY_API_TOKEN"))

run_input = {
    "searchStringsArray": ["restaurants"],
    "locationQuery": "Lagos, Nigeria",
    "maxCrawledPlacesPerSearch": 20,
    "language": "en",
}

print("Running Actor...")

run = client.actor("compass/crawler-google-places").call(run_input=run_input)

dataset_id = run["defaultDatasetId"]

# Collect all results
results = list(client.dataset(dataset_id).iterate_items())

for item in results[:5]:
    print(item["title"], "| Rating:", item.get("totalScore"))

    # Convert results to DataFrame
df = pd.DataFrame(results)

# ✅ Extract real coordinates
df["lat"] = df["location"].apply(lambda x: x.get("lat") if isinstance(x, dict) else None)
df["lng"] = df["location"].apply(lambda x: x.get("lng") if isinstance(x, dict) else None)

# Save updated CSV with coordinates
df.to_csv("lagos_restaurants.csv", index=False)

print("✅ CSV updated with coordinates")

# Convert to DataFrame
df = pd.DataFrame(results)

# Add rating categories
df["rating_category"] = pd.cut(
    df["totalScore"],
    bins=[0, 2.5, 3.5, 4.5, 5],
    labels=["Poor", "Average", "Good", "Excellent"]
)


# Find struggling businesses
print("\n⚠️ Low-rated businesses (below 3.5):")

low_rated = df[df["totalScore"] < 3.5]

print(low_rated[["title", "totalScore", "address"]])


# Show selected columns
print("\n📊 Data Preview:")
print(df[["title", "totalScore", "address"]].head())

# STEP 5: Save as CSV
df.to_csv("lagos_restaurants.csv", index=False)
print("\n💾 Saved as lagos_restaurants.csv")

# STEP 6: Basic analysis
print("\n📈 Average rating:")
print(df["totalScore"].mean())

print("\n🏆 Top 5 highest rated:")
print(df.sort_values(by="totalScore", ascending=False)[["title", "totalScore"]].head())

# STEP 7: Save raw JSON too (optional)
with open("output.json", "w") as f:
    json.dump(results, f, indent=2)

