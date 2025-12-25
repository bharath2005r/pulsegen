# 📊 Zomato Review Trend Analysis System

This project is a **Python-based trend discovery system** that analyzes **Zomato app reviews** over time to identify **recurring customer issues and trends** such as delivery delays, food quality problems, app crashes, and payment issues.

The system follows a **multi-phase pipeline**:
1. Review collection  
2. Daily batching  
3. Topic discovery  
4. Topic normalization  
5. Trend aggregation and reporting  

---

## 🚀 Project Features

- Scrapes **large-scale Zomato app reviews**
- Converts reviews into **daily JSON batches**
- Automatically **detects key problem topics**
- Normalizes similar topics using **string similarity**
- Generates a **31-day trend report** in CSV format
- Modular **agent-based architecture**

---

## 🗂️ Project Structure

```
project-root/
│
├── agents/
│   ├── topic_discovery_agent.py
│   └── topic_normalization_agent.py
│
├── data/
│   ├── zomato_reviews_2024_2025.csv
│   └── daily_batches/
│       ├── 2025-01-01.json
│       ├── 2025-01-02.json
│       └── ...
│
├── output/
│   └── trend_report.csv
│
├── prepare_daily_batches.py
├── scripts.py
├── main.py
└── README.md
```

---

## ⚙️ Workflow Explanation

### 1️⃣ Review Collection
Reviews are scraped from the **Zomato Android app** using Google Play Scraper and stored as a CSV file.

- Filters reviews from **2024 onwards**
- Extracts review text, date, rating, and likes  
- Output: `zomato_reviews_2024_2025.csv`

---

### 2️⃣ Daily Batch Preparation
The CSV reviews are split into **daily JSON batches** to control processing scope.

- Maximum **20 reviews per day**
- Sorted by date
- Stored as JSON files  

Script: `prepare_daily_batches.py`

---

### 3️⃣ Topic Discovery Agent
This agent scans review text for **predefined keywords** and extracts raw problem topics.

Examples:
- `late` → delivery delay  
- `cold`, `stale` → food quality issue  
- `crash`, `bug` → app issues  

File: `topic_discovery_agent.py`

---

### 4️⃣ Topic Normalization Agent
Normalizes similar topics using **string similarity matching** to avoid duplicates.

- Uses `SequenceMatcher`
- Merges similar topics above a similarity threshold  

File: `topic_normalization_agent.py`

---

### 5️⃣ Trend Aggregation & Report Generation
The main pipeline processes all daily batches and builds a **trend matrix**.

- Rows → Topics  
- Columns → Dates  
- Values → Frequency  

Final output:
```
output/trend_report.csv
```

Main script: `main.py`

---

## 📈 Output Example

| Topic               | 2025-01-01 | 2025-01-02 |
|--------------------|-----------:|-----------:|
| delivery delay     | 3          | 5          |
| food quality issue | 2          | 1          |
| app crash          | 1          | 0          |

---

## 🛠️ Requirements

```bash
pip install pandas google-play-scraper
```

---

## ▶️ How to Run the Project

```bash
python scripts.py
python prepare_daily_batches.py
python main.py
```

---

