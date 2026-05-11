# Music Discovery Engine

Phase 1 scaffold for a mood-based recommendation project using FastAPI and PostgreSQL.

## Stack
- FastAPI for API endpoints and service wiring.
- PostgreSQL for users, tracks, and saved mood vectors.
- Spotify Web API for audio feature collection.

## Quick Start
1. Create a virtual environment and install dependencies:
   - `python -m venv venv`
   - `venv\Scripts\activate`
   - `pip install -r requirements.txt`
2. Copy `.env.example` to `.env` and fill in Spotify credentials.
3. Create the database and apply schema:
   - Option A (if `psql` is installed): `psql -U postgres -d music_discovery -f db/schema.sql`
   - Option B (no `psql` needed): `python scripts/apply_schema.py`
4. Run the API:
   - `uvicorn app.main:app --reload`
5. Test endpoints:
   - `GET /health`
   - `GET /spotify/test-token`

## Seed Data Script
Run:
- `python scripts/fetch_seed_tracks.py`

This script pulls top tracks for Slowdive, Cage the Elephant, and MGMT, stores a CSV in `data/processed/seed_tracks.csv`, and upserts track features into `tracks`.
