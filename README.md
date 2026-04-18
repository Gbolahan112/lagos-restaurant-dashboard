# 🍽️ Lagos Restaurant Market Intelligence Dashboard

## 📌 Overview

A data-driven analytics dashboard that transforms raw restaurant data in Lagos into actionable market insights.
Built to help businesses, analysts, and decision-makers understand competitive performance, customer sentiment, and location-based opportunities.

<img width="1902" height="986" alt="Screenshot 2026-04-18 094108" src="https://github.com/user-attachments/assets/2f6df2a8-be5f-4308-97f1-e5bad2e218a4" />

<img width="1906" height="663" alt="Screenshot 2026-04-18 094147" src="https://github.com/user-attachments/assets/218c7b10-cc2c-4a18-926b-24f249668591" />


<img width="1900" height="759" alt="Screenshot 2026-04-18 094232" src="https://github.com/user-attachments/assets/0ca2b0f0-dbd7-40c6-9985-7ce838d972c8" />



---

## 🎯 The Problem

Restaurant owners and stakeholders often operate with limited visibility into:

* Competitor performance across different areas
* Customer rating patterns and satisfaction trends
* High-density zones and underserved locations

This lack of insight makes it difficult to make informed business decisions.

---

## 💡 The Solution

This project leverages web scraping via Apify to collect real-world restaurant data and converts it into an interactive intelligence dashboard.

The platform enables users to:

* Analyze restaurant performance across Lagos
* Identify top-performing competitors
* Detect underperforming businesses and market gaps
* Explore geographic distribution using an interactive map

---

## ⚙️ Tech Stack

* Python
* Pandas
* Streamlit
* Apify (data collection pipeline)

---

## 🔍 Key Features

* 📊 **Performance Metrics**
  Track total restaurants, average ratings, and top scores

* 🏆 **Competitive Benchmarking**
  Identify high-performing restaurants

* ⚠️ **Opportunity Detection**
  Highlight underperforming businesses for potential improvement or targeting

* 🗺️ **Geospatial Insights**
  Interactive map with color-coded performance indicators

* 🎯 **Dynamic Filtering**
  Filter restaurants by rating and search criteria

---

## 📊 Insights Generated

* Areas with high restaurant density
* Distribution of customer ratings
* Performance gaps between competitors
* Identification of potential market opportunities

---

## 💼 Business Value

This dashboard serves as a lightweight market intelligence tool that can support:

* 📈 Business strategy and expansion decisions
* 🎯 Targeted marketing and outreach
* 📍 Location analysis for new restaurant ventures
* 🧠 Data-driven decision-making

---

## 🚀 Getting Started

```bash
pip install -r requirements.txt
streamlit run dashboard.py
```

---

## 🔮 Future Enhancements

* Advanced filtering (location-based segmentation)
* Restaurant clustering and hotspot detection
* Time-series tracking for performance trends
* Automated data pipeline updates

---

## 👤 Author

Built by Gbolahan – Data Analytics




## Project Structure

```text
social_media_tracker/
|-- streamlit_version/
|   |-- app.py
|   |-- campaign_data.xlsx
|   |-- requirements.txt
|   `-- README.md
|-- flask_version/
|   |-- backend/
|   |   |-- flask_app.py
|   |   `-- app.db
|   |-- frontend/
|   |   |-- app.js
|   |   |-- index.html
|   |   |-- package.json
|   |   `-- package-lock.json
|   |-- requirements.txt
|   `-- README.md
|-- .gitignore
`-- README.md
```

## Run The Streamlit Version

```powershell
cd C:\Users\user\OneDrive\Desktop\social_media_tracker
.venv\Scripts\Activate.ps1
pip install -r streamlit_version\requirements.txt
streamlit run streamlit_version\app.py
```

## Run The Flask Version

```powershell
cd C:\Users\user\OneDrive\Desktop\social_media_tracker
.venv\Scripts\Activate.ps1
pip install -r flask_version\requirements.txt
cd flask_version\backend
python flask_app.py
```

Then open:

```text
http://127.0.0.1:5000
```

## Which Version To Use

- Choose `streamlit_version` for quick demos and lightweight analysis.
- Choose `flask_version` for the richer full-stack portfolio app.

## Live Demo

[Streamlit demo](https://universaldataanalyzer-gwfzsegpdzkqwav8bmo7zh.streamlit.app/)
