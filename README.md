# NASA Near-Earth Object (NEO) Tracking & Insights

## Project Overview

This project focuses on collecting, processing, analysing, and visualising Near-Earth Object (NEO) data using NASA's public NEO API.

The project retrieves asteroid information and close-approach events, cleans and organises the data, stores it in a relational SQLite database, and performs SQL-based analysis. An interactive Streamlit dashboard allows users to explore asteroid information and filter close-approach records.

## Technologies Used

- **Python:** Data collection and processing
- **NASA NEO API:** Asteroid and close-approach data
- **Pandas:** Data cleaning and manipulation
- **SQLite:** Relational database management
- **SQL:** Data querying and analysis
- **Streamlit:** Interactive dashboard
- **Google Colab:** Development environment

## Project Features

### 1. Data Collection
- Retrieves Near-Earth Object data from NASA's public API.
- Collects up to 10,000 asteroid feed records.
- Handles API pagination to retrieve additional records.
- Extracts asteroid characteristics and close-approach information.

### 2. Data Cleaning and Processing
- Handles missing and null values.
- Converts numerical fields into appropriate data types.
- Processes close-approach dates.
- Removes duplicate asteroid records and close-approach events.
- Organises the data into two structured datasets.

### 3. Database Creation
Creates a SQLite database named `nasa_asteroids.db` containing two relational tables:

- **asteroids:** Stores asteroid identification, name, absolute magnitude, estimated diameter, and hazardous classification.
- **close_approach:** Stores approach dates, relative velocity, astronomical distance, lunar distance, miss distance, and orbiting body.

### 4. SQL Analysis
Implements 15 SQL queries to investigate:

- Number of close approaches per asteroid.
- Average asteroid velocity.
- Ten fastest asteroids.
- Potentially hazardous asteroids with more than three approaches.
- Month with the highest number of approaches.
- Fastest recorded close approach.
- Asteroids ranked by estimated diameter.
- Changes in miss distance over successive approaches.
- Closest approach date and distance for each asteroid.
- Asteroids travelling faster than 50,000 km/h.
- Monthly close-approach counts.
- Asteroid brightness.
- Hazardous versus non-hazardous asteroid counts.
- Asteroids passing closer than the Moon.
- Asteroids approaching within 0.05 AU.

### 5. Interactive Streamlit Dashboard
[Access the NASA NEO Tracking & Insights Dashboard]([https://light-poems-grab.loca.lt/])
The dashboard provides:
- A dropdown menu to explore the 15 SQL analyses.
- Date-range filtering.
- Astronomical Unit (AU) filtering.
- Lunar distance filtering.
- Relative velocity filtering.
- Estimated diameter filtering.
- Potentially hazardous asteroid filtering.
- Interactive data tables displaying filtered results.

## Live Dashboard

[Access the NASA NEO Tracking & Insights Dashboard]([https://light-poems-grab.loca.lt/])

*Note: The dashboard is hosted through a temporary LocalTunnel connection and requires the Google Colab session to remain active.*

## Data Source

NASA Near-Earth Object Web Service (NeoWs)

https://api.nasa.gov/

## How to Run the Project

1. Open the project notebook in Google Colab.
2. Configure a NASA API key using Google Colab Secrets under the name `NASA_API_KEY`.
3. Run the notebook cells to retrieve and process NASA asteroid data.
4. Execute the database creation and SQL analysis sections.
5. Generate the Streamlit application.
6. Launch the Streamlit dashboard and establish a LocalTunnel connection to access it.

## Project Objective

The objective of this project is to demonstrate the application of Python programming, API integration, data cleaning, relational database management, SQL querying, and interactive data visualisation to explore and analyse near-Earth asteroid activity.
