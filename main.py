import os
import json
import pandas as pd
from collections import defaultdict

from agents.topic_discovery_agent import TopicDiscoveryAgent
from agents.topic_normalization_agent import TopicNormalizationAgent

DAILY_BATCH_FOLDER = "data/daily_batches"
OUTPUT_FOLDER = "output"

os.makedirs(OUTPUT_FOLDER, exist_ok=True)

# Initialize agents
discovery_agent = TopicDiscoveryAgent()
normalization_agent = TopicNormalizationAgent()

trend_data = defaultdict(lambda: defaultdict(int))
all_dates = []

# Process each daily batch
for file in sorted(os.listdir(DAILY_BATCH_FOLDER)):
    if not file.endswith(".json"):
        continue

    with open(os.path.join(DAILY_BATCH_FOLDER, file), "r", encoding="utf-8") as f:
        data = json.load(f)

    date = data["date"]
    reviews = data["reviews"]
    all_dates.append(date)

    # Phase 2: Topic discovery
    raw_topics = discovery_agent.extract_topics(reviews)

    # Phase 3: Topic normalization
    normalized_topics = normalization_agent.normalize(raw_topics)

    # Phase 4: Trend aggregation
    for topic in normalized_topics:
        trend_data[topic][date] += 1

# Convert to DataFrame
df = pd.DataFrame(trend_data).fillna(0).astype(int).T

# Keep only last 31 days
unique_dates = sorted(set(all_dates))
last_31_days = unique_dates[-31:]

df = df.reindex(columns=last_31_days, fill_value=0)

# Save output
output_path = os.path.join(OUTPUT_FOLDER, "trend_report.csv")
df.to_csv(output_path)

print(f"✅ Trend report generated successfully: {output_path}")
