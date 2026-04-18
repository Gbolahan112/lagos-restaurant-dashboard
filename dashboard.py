
import streamlit as st
import pandas as pd

st.set_page_config(page_title="Lagos Restaurant Dashboard", layout="wide")

df = pd.read_csv("lagos_restaurants.csv")

import ast  # 👈 add this at the top if not already

# Convert string → dictionary
df["location"] = df["location"].apply(
    lambda x: ast.literal_eval(x) if isinstance(x, str) else x
)

# Extract lat/lng
df["lat"] = df["location"].apply(
    lambda x: x.get("lat") if isinstance(x, dict) else None
)

df["lng"] = df["location"].apply(
    lambda x: x.get("lng") if isinstance(x, dict) else None
)

# ✅ ADD THIS RIGHT HERE
# If lat/lng not present, create dummy safe columns
if "lat" not in df.columns:
    df["lat"] = 6.5244  # Lagos default

if "lng" not in df.columns:
    df["lng"] = 3.3792

st.title("🍽️ Lagos Restaurant Intelligence Dashboard")
st.markdown("Real-time insights into Lagos restaurant performance")

# --- SIDEBAR ---
st.sidebar.header("🔍 Filters")

min_rating = st.sidebar.slider("Minimum Rating", 0.0, 5.0, 3.0)
search = st.sidebar.text_input("Search Restaurant")

filtered_df = df[df["totalScore"] >= min_rating]

if search:
    filtered_df = filtered_df[
        filtered_df["title"].str.contains(search, case=False)
    ]

# --- KPI SECTION ---
st.subheader("📊 Key Performance Indicators")

col1, col2, col3 = st.columns(3)

col1.metric("📍 Total Restaurants", len(filtered_df))
col2.metric("⭐ Average Rating", round(filtered_df["totalScore"].mean(), 2))
col3.metric("🏆 Highest Rating", filtered_df["totalScore"].max())

# --- MAIN LAYOUT ---
colA, colB = st.columns(2)

# LEFT: TABLE
with colA:
    st.subheader("📋 Restaurant List")
    st.dataframe(filtered_df[["title", "totalScore", "address"]])

# RIGHT: TOP PERFORMERS
with colB:
    st.subheader("🏆 Top Performers")
    top = filtered_df.sort_values(by="totalScore", ascending=False).head(10)
    st.dataframe(top[["title", "totalScore"]])

# --- LOW PERFORMERS ---
st.subheader("⚠️ Businesses That Need Improvement")

low = df[df["totalScore"] < 3.5]

st.dataframe(low[["title", "totalScore", "address"]])

# Extract latitude & longitude
df["lat"] = df["location"].apply(lambda x: x.get("lat") if isinstance(x, dict) else None)
df["lng"] = df["location"].apply(lambda x: x.get("lng") if isinstance(x, dict) else None)

# --- CHART ---

import pydeck as pdk

st.subheader("🗺️ Restaurant Locations (Interactive Map)")

# Clean data
map_df = df.dropna(subset=["lat", "lng"])

#Handle missing values (PUT IT HERE ✅)
map_df["title"] = map_df["title"].fillna("Unknown")
map_df["address"] = map_df["address"].fillna("No address")

st.write(map_df[["title", "lat", "lng"]].head())

# 🎨 Color logic
def get_color(rating):
    if rating >= 4.5:
        return [0, 200, 0]
    elif rating >= 3.5:
        return [255, 165, 0]
    else:
        return [255, 0, 0]

map_df["color"] = map_df["totalScore"].apply(get_color)


# 🗺️ Layer
layer = pdk.Layer(
    "ScatterplotLayer",
    data=map_df,
    get_position=["lng", "lat"],   # 👈 FIXED (list not string)
    get_color="color",
    get_radius=150,
    pickable=True,
    auto_highlight=True,           # 👈 IMPORTANT
)

# ✅ Tooltip (must match column names exactly)
tooltip = {
    "html": "<b>{title}</b><br/>⭐ Rating: {totalScore}<br/>{address}",
    "style": {"backgroundColor": "steelblue", "color": "white"}
}

# View
view_state = pdk.ViewState(
    latitude=map_df["lat"].mean(),
    longitude=map_df["lng"].mean(),
    zoom=12,
)

# Render
st.pydeck_chart(pdk.Deck(
    layers=[layer],
    initial_view_state=view_state,
    tooltip=tooltip
))