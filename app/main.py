from fastapi import FastAPI

from app.config import settings
from app.spotify import SpotifyClientError, build_spotify_client


app = FastAPI(title="Music Discovery Engine API", version="0.1.0")


@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/spotify/test-token")
def spotify_test_token() -> dict[str, str]:
    try:
        client = build_spotify_client()
        token = client.get_access_token()
        return {"status": "ok", "token_preview": f"{token[:8]}..."}
    except SpotifyClientError as exc:
        return {"status": "error", "message": str(exc)}


@app.get("/config")
def config_check() -> dict[str, str]:
    return {
        "spotify_api_base_url": settings.spotify_api_base_url,
        "database_url_preview": settings.database_url.split("@")[-1],
    }
