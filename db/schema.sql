CREATE TABLE IF NOT EXISTS users (
    id SERIAL PRIMARY KEY,
    email TEXT UNIQUE NOT NULL,
    display_name TEXT,
    created_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS tracks (
    id SERIAL PRIMARY KEY,
    spotify_id TEXT UNIQUE NOT NULL,
    track_name TEXT NOT NULL,
    artist_name TEXT NOT NULL,
    energy NUMERIC(6,5),
    valence NUMERIC(6,5),
    acousticness NUMERIC(6,5),
    instrumentalness NUMERIC(6,5),
    fetched_at TIMESTAMPTZ DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS saved_moods (
    id SERIAL PRIMARY KEY,
    user_id INTEGER NOT NULL REFERENCES users(id) ON DELETE CASCADE,
    mood_name TEXT NOT NULL,
    target_energy NUMERIC(6,5),
    target_valence NUMERIC(6,5),
    target_acousticness NUMERIC(6,5),
    target_instrumentalness NUMERIC(6,5),
    created_at TIMESTAMPTZ DEFAULT NOW()
);
