# Project Plan: Mood-Based Music Discovery Engine

## Overview
A web application that recommends music based on sonic qualities and "mood" rather than traditional genre classifications. The tool will pull audio features from a music API, process them through a custom similarity algorithm, and display the results in a clean interface.

## Tech Stack
* **Backend / Data Processing:** Python (Pandas, Scikit-learn) for feature engineering and recommendation logic.
* **API / Routing:** Node.js (Express) or Python (FastAPI).
* **Database:** PostgreSQL to store user preferences, cached track features, and historical discovery data.
* **Frontend:** React or Vite, drawing inspiration from clean design systems like Apple Music.
* **Development Tools:** Cursor for AI-assisted coding and algorithm generation.
* **Documentation:** Obsidian markdown files synced via Git.

## Phase 1: Data Acquisition and Pipeline Setup
1.  **API Authentication:** Set up OAuth 2.0 flow for the Spotify Web API to access the `GET /audio-features/{id}` endpoint.
2.  **Data Extraction Script:** Write a Python script to pull down track data. Focus on extracting key metrics:
    * Energy
    * Valence
    * Acousticness
    * Instrumentalness
3.  **Seed Data Collection:** Build an initial dataset using specific benchmark artists (Slowdive, Cage the Elephant, MGMT) to test the baseline accuracy of the audio features.
4.  **Database Schema:** Set up PostgreSQL tables for `Users`, `Tracks` (storing the Spotify ID and audio features), and `Saved_Moods`.

## Phase 2: The Recommendation Engine
1.  **Feature Engineering with Pandas:** Clean and normalize the incoming API data. 
2.  **Mood Vector Definitions:** Define specific target vectors. For example, a "Shoegaze" vector might require low valence, high energy, and low acousticness.
3.  **Similarity Algorithm:** Implement Cosine Similarity or Euclidean Distance using Scikit-learn. The algorithm will compare a user's inputted "Target Mood" vector against the dataset.
4.  **TF-IDF Integration (Optional):** If scraping track reviews or descriptions, implement a TF-IDF pipeline to add textual sentiment analysis to the numerical audio features.

## Phase 3: Frontend Development
1.  **UI Scaffolding:** Initialize a React/Vite project.
2.  **Input Controls:** Create a dashboard with sliders for the user to dictate their desired audio features.
3.  **Data Visualization:** Implement a radar chart component to visually map how the recommended tracks align with the user's requested mood.
4.  **Playback Integration:** Embed the Spotify web player widget so users can preview the recommended tracks directly in the app.

## Phase 4: Refinement and Documentation
1.  **Iterative Testing:** Refine the similarity weights. Ensure the algorithm accurately distinguishes between a heavy alternative rock track and an upbeat pop track.
2.  **Documentation:** Keep a running log of API challenges and algorithm adjustments in an Obsidian vault. 
3.  **Export Feature:** Build a function to export the daily or weekly discovery playlists as formatted Markdown lists.
4.  **Deployment:** Containerize the application or deploy the backend and frontend separately to standard hosting services.
