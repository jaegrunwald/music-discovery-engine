from __future__ import annotations

from dataclasses import dataclass
from typing import Any

import requests

from app.config import settings


class SpotifyClientError(Exception):
    pass


@dataclass
class SpotifyClient:
    client_id: str
    client_secret: str
    token_url: str
    api_base_url: str
    _access_token: str | None = None

    def get_access_token(self) -> str:
        if self._access_token:
            return self._access_token

        response = requests.post(
            self.token_url,
            data={"grant_type": "client_credentials"},
            auth=(self.client_id, self.client_secret),
            timeout=20,
        )
        if response.status_code != 200:
            raise SpotifyClientError(f"Token request failed: {response.status_code} {response.text}")

        token_payload = response.json()
        self._access_token = token_payload.get("access_token")
        if not self._access_token:
            raise SpotifyClientError("Spotify token payload missing access_token.")

        return self._access_token

    def get_audio_features(self, track_id: str) -> dict[str, Any]:
        token = self.get_access_token()
        response = requests.get(
            f"{self.api_base_url}/audio-features/{track_id}",
            headers={"Authorization": f"Bearer {token}"},
            timeout=20,
        )
        if response.status_code != 200:
            raise SpotifyClientError(
                f"Audio features request failed for {track_id}: {response.status_code} {response.text}"
            )
        return response.json()

    def get_artist_top_tracks(self, artist_id: str, market: str = "US") -> list[dict[str, Any]]:
        token = self.get_access_token()
        response = requests.get(
            f"{self.api_base_url}/artists/{artist_id}/top-tracks",
            headers={"Authorization": f"Bearer {token}"},
            params={"market": market},
            timeout=20,
        )
        if response.status_code != 200:
            raise SpotifyClientError(
                f"Top tracks request failed for {artist_id}: {response.status_code} {response.text}"
            )
        return response.json().get("tracks", [])


def build_spotify_client() -> SpotifyClient:
    if not settings.spotify_client_id or not settings.spotify_client_secret:
        raise SpotifyClientError("Set SPOTIFY_CLIENT_ID and SPOTIFY_CLIENT_SECRET in your .env file.")

    return SpotifyClient(
        client_id=settings.spotify_client_id,
        client_secret=settings.spotify_client_secret,
        token_url=settings.spotify_token_url,
        api_base_url=settings.spotify_api_base_url,
    )
