
import sqlite3
import pandas as pd
import streamlit as st
import os

st.set_page_config(page_title="NASA NEO Tracker", layout="wide")
st.title("NASA Near-Earth Object (NEO) Tracking & Insights")
st.write("Explore asteroid close approaches using NASA data.")

DB_PATH = "nasa_asteroids.db"

QUERIES = {
    "1. Count approaches per asteroid": "SELECT a.neo_reference_id, a.name, COUNT(ca.approach_id) AS approach_count FROM asteroids a JOIN close_approach ca USING (neo_reference_id) GROUP BY a.neo_reference_id, a.name ORDER BY approach_count DESC;",
    "2. Average velocity per asteroid": "SELECT a.neo_reference_id, a.name, ROUND(AVG(ca.relative_velocity_kmph), 2) AS average_velocity_kmph FROM asteroids a JOIN close_approach ca USING (neo_reference_id) GROUP BY a.neo_reference_id, a.name ORDER BY average_velocity_kmph DESC;",
    "3. Top 10 fastest asteroids": "SELECT a.neo_reference_id, a.name, MAX(ca.relative_velocity_kmph) AS maximum_velocity_kmph FROM asteroids a JOIN close_approach ca USING (neo_reference_id) GROUP BY a.neo_reference_id, a.name ORDER BY maximum_velocity_kmph DESC LIMIT 10;",
    "4. Hazardous asteroids with more than 3 approaches": "SELECT a.neo_reference_id, a.name, COUNT(ca.approach_id) AS approach_count FROM asteroids a JOIN close_approach ca USING (neo_reference_id) WHERE a.is_potentially_hazardous_asteroid = 1 GROUP BY a.neo_reference_id, a.name HAVING COUNT(ca.approach_id) > 3 ORDER BY approach_count DESC;",
    "5. Month with the most approaches": "SELECT strftime('%m', close_approach_date) AS month_number, COUNT(*) AS approach_count FROM close_approach GROUP BY month_number ORDER BY approach_count DESC LIMIT 1;",
    "6. Fastest-ever approach": "SELECT a.name, ca.neo_reference_id, ca.close_approach_date, ca.relative_velocity_kmph FROM close_approach ca JOIN asteroids a USING (neo_reference_id) ORDER BY ca.relative_velocity_kmph DESC LIMIT 1;",
    "7. Asteroids sorted by maximum estimated diameter": "SELECT neo_reference_id, name, estimated_diameter_max_km FROM asteroids ORDER BY estimated_diameter_max_km DESC;",
    "8. Asteroids getting nearer over consecutive approaches": "WITH x AS (SELECT a.name, ca.neo_reference_id, ca.close_approach_date, ca.miss_distance_km, LAG(ca.miss_distance_km) OVER (PARTITION BY ca.neo_reference_id ORDER BY ca.close_approach_date) AS previous_miss_distance_km FROM close_approach ca JOIN asteroids a USING (neo_reference_id)) SELECT * FROM x WHERE previous_miss_distance_km IS NOT NULL AND miss_distance_km < previous_miss_distance_km ORDER BY neo_reference_id, close_approach_date;",
    "9. Closest approach date and distance for each asteroid": "WITH x AS (SELECT a.neo_reference_id, a.name, ca.close_approach_date, ca.miss_distance_km, ROW_NUMBER() OVER (PARTITION BY a.neo_reference_id ORDER BY ca.miss_distance_km) AS rn FROM asteroids a JOIN close_approach ca USING (neo_reference_id)) SELECT neo_reference_id, name, close_approach_date, miss_distance_km FROM x WHERE rn = 1 ORDER BY miss_distance_km;",
    "10. Asteroids travelling faster than 50,000 km/h": "SELECT DISTINCT a.neo_reference_id, a.name, ca.relative_velocity_kmph, ca.close_approach_date FROM asteroids a JOIN close_approach ca USING (neo_reference_id) WHERE ca.relative_velocity_kmph > 50000 ORDER BY ca.relative_velocity_kmph DESC;",
    "11. Number of approaches per month": "SELECT strftime('%Y-%m', close_approach_date) AS year_month, COUNT(*) AS approach_count FROM close_approach GROUP BY year_month ORDER BY year_month;",
    "12. Asteroid with highest brightness (lowest magnitude)": "SELECT neo_reference_id, name, absolute_magnitude_h FROM asteroids WHERE absolute_magnitude_h IS NOT NULL ORDER BY absolute_magnitude_h ASC LIMIT 1;",
    "13. Hazardous versus non-hazardous asteroid counts": "SELECT CASE WHEN is_potentially_hazardous_asteroid = 1 THEN 'Potentially hazardous' ELSE 'Not potentially hazardous' END AS hazard_status, COUNT(*) AS asteroid_count FROM asteroids GROUP BY is_potentially_hazardous_asteroid;",
    "14. Asteroids passing closer than the Moon (less than 1 LD)": "SELECT a.name, ca.neo_reference_id, ca.close_approach_date, ca.miss_distance_lunar, ca.miss_distance_km FROM asteroids a JOIN close_approach ca USING (neo_reference_id) WHERE ca.miss_distance_lunar < 1 ORDER BY ca.miss_distance_lunar;",
    "15. Asteroids within 0.05 AU": "SELECT a.name, ca.neo_reference_id, ca.close_approach_date, ca.astronomical FROM asteroids a JOIN close_approach ca USING (neo_reference_id) WHERE ca.astronomical < 0.05 ORDER BY ca.astronomical;"
}

@st.cache_data
def load_data():
    with sqlite3.connect(DB_PATH) as connection:
        asteroids = pd.read_sql_query("SELECT * FROM asteroids", connection)
        approaches = pd.read_sql_query("SELECT * FROM close_approach", connection)
    return asteroids, approaches

asteroids, approaches = load_data()

st.sidebar.header("SQL Analysis")
selected_query = st.sidebar.selectbox("Choose one of the 15 SQL questions", list(QUERIES.keys()))
st.subheader(selected_query)
with sqlite3.connect(DB_PATH) as connection:
    query_result = pd.read_sql_query(QUERIES[selected_query], connection)
st.dataframe(query_result, use_container_width=True)

st.divider()
st.header("Filter asteroid close approaches")

min_date = pd.to_datetime(approaches["close_approach_date"]).min().date()
max_date = pd.to_datetime(approaches["close_approach_date"]).max().date()
date_range = st.date_input("Close-approach date range", value=(min_date, max_date), min_value=min_date, max_value=max_date)

c1, c2, c3 = st.columns(3)
with c1:
    au_max = float(approaches["astronomical"].max())
    au_range = st.slider("Astronomical Units (AU)", 0.0, max(au_max, 0.01), (0.0, max(au_max, 0.01)))
with c2:
    ld_max = float(approaches["miss_distance_lunar"].max())
    ld_range = st.slider("Lunar distance (LD)", 0.0, max(ld_max, 1.0), (0.0, max(ld_max, 1.0)))
with c3:
    velocity_max = float(approaches["relative_velocity_kmph"].max())
    velocity_range = st.slider("Relative velocity (km/h)", 0.0, max(velocity_max, 1.0), (0.0, max(velocity_max, 1.0)))

c4, c5, c6 = st.columns(3)
with c4:
    diameter_min_max = float(asteroids["estimated_diameter_min_km"].max())
    diameter_min_range = st.slider("Minimum estimated diameter (km)", 0.0, max(diameter_min_max, 0.01), (0.0, max(diameter_min_max, 0.01)))
with c5:
    diameter_max_max = float(asteroids["estimated_diameter_max_km"].max())
    diameter_max_range = st.slider("Maximum estimated diameter (km)", 0.0, max(diameter_max_max, 0.01), (0.0, max(diameter_max_max, 0.01)))
with c6:
    hazard_choice = st.selectbox("Hazardous state", ["All", "Potentially hazardous", "Not potentially hazardous"])

if len(date_range) == 2:
    start_date, end_date = date_range
else:
    start_date = end_date = date_range[0]

sql = """
SELECT a.neo_reference_id, a.name, a.absolute_magnitude_h,
       a.estimated_diameter_min_km, a.estimated_diameter_max_km,
       a.is_potentially_hazardous_asteroid, ca.close_approach_date,
       ca.relative_velocity_kmph, ca.astronomical,
       ca.miss_distance_km, ca.miss_distance_lunar, ca.orbiting_body
FROM asteroids a
JOIN close_approach ca ON a.neo_reference_id = ca.neo_reference_id
WHERE date(ca.close_approach_date) BETWEEN date(?) AND date(?)
  AND ca.astronomical BETWEEN ? AND ?
  AND ca.miss_distance_lunar BETWEEN ? AND ?
  AND ca.relative_velocity_kmph BETWEEN ? AND ?
  AND a.estimated_diameter_min_km BETWEEN ? AND ?
  AND a.estimated_diameter_max_km BETWEEN ? AND ?
"""
params = [str(start_date), str(end_date), *au_range, *ld_range, *velocity_range,
          *diameter_min_range, *diameter_max_range]
if hazard_choice == "Potentially hazardous":
    sql += " AND a.is_potentially_hazardous_asteroid = 1"
elif hazard_choice == "Not potentially hazardous":
    sql += " AND a.is_potentially_hazardous_asteroid = 0"
sql += " ORDER BY ca.close_approach_date, ca.miss_distance_km"

with sqlite3.connect(DB_PATH) as connection:
    filtered = pd.read_sql_query(sql, connection, params=params)
st.write("Matching close-approach records:", len(filtered))
st.dataframe(filtered, use_container_width=True)
