import os
from dataclasses import dataclass
from pathlib import Path

from dotenv import load_dotenv


PROJECT_ROOT = Path(__file__).resolve().parents[1]
load_dotenv(dotenv_path=PROJECT_ROOT / ".env")


@dataclass(frozen=True)
class Settings:
    spotify_client_id: str = os.getenv("SPOTIFY_CLIENT_ID", "")
    spotify_client_secret: str = os.getenv("SPOTIFY_CLIENT_SECRET", "")
    spotify_token_url: str = os.getenv("SPOTIFY_TOKEN_URL", "https://accounts.spotify.com/api/token")
    spotify_api_base_url: str = os.getenv("SPOTIFY_API_BASE_URL", "https://api.spotify.com/v1")
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@localhost:5432/music_discovery",
    )


settings = Settings()
