from __future__ import annotations

from pathlib import Path
import sys

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

import pandas as pd
from sqlalchemy import text

from app.db import engine
from app.spotify import SpotifyClientError, build_spotify_client


BENCHMARK_ARTISTS = {
    "Slowdive": "72X6FHxaShda0XeQw3vbeF",
    "Cage the Elephant": "26T3LtbuGT1Fu9m0eRq5X3",
    "MGMT": "0SwO7SWeDHJijQ3XNS7xEE",
}


def collect_seed_rows() -> list[dict]:
    client = build_spotify_client()
    rows: list[dict] = []

    for artist_name, artist_id in BENCHMARK_ARTISTS.items():
        tracks = client.get_artist_top_tracks(artist_id=artist_id, market="US")
        for track in tracks:
            track_id = track.get("id")
            if not track_id:
                continue

            features = client.get_audio_features(track_id)
            rows.append(
                {
                    "spotify_id": track_id,
                    "track_name": track.get("name", ""),
                    "artist_name": artist_name,
                    "energy": features.get("energy"),
                    "valence": features.get("valence"),
                    "acousticness": features.get("acousticness"),
                    "instrumentalness": features.get("instrumentalness"),
                }
            )

    return rows


def save_csv(rows: list[dict]) -> Path:
    output_dir = Path("data/processed")
    output_dir.mkdir(parents=True, exist_ok=True)
    output_file = output_dir / "seed_tracks.csv"

    df = pd.DataFrame(rows).drop_duplicates(subset=["spotify_id"])
    df.to_csv(output_file, index=False)
    return output_file


def upsert_tracks(rows: list[dict]) -> int:
    deduped = pd.DataFrame(rows).drop_duplicates(subset=["spotify_id"]).to_dict("records")
    if not deduped:
        return 0

    query = text(
        """
        INSERT INTO tracks (
            spotify_id, track_name, artist_name, energy, valence, acousticness, instrumentalness
        ) VALUES (
            :spotify_id, :track_name, :artist_name, :energy, :valence, :acousticness, :instrumentalness
        )
        ON CONFLICT (spotify_id) DO UPDATE SET
            track_name = EXCLUDED.track_name,
            artist_name = EXCLUDED.artist_name,
            energy = EXCLUDED.energy,
            valence = EXCLUDED.valence,
            acousticness = EXCLUDED.acousticness,
            instrumentalness = EXCLUDED.instrumentalness,
            fetched_at = NOW()
        """
    )

    with engine.begin() as connection:
        connection.execute(query, deduped)

    return len(deduped)


if __name__ == "__main__":
    try:
        rows = collect_seed_rows()
        csv_path = save_csv(rows)
        upserted = upsert_tracks(rows)
        print(f"Saved CSV: {csv_path}")
        print(f"Upserted tracks: {upserted}")
    except SpotifyClientError as exc:
        print(f"Spotify error: {exc}")
