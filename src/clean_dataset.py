import numpy as np
import pandas as pd

REQUIRED_COLS = ["track_name", "track_artist", "playlist_genre", "tempo", "key", 
                    "energy", "track_popularity", "danceability", "liveness"]

MAX_MISSING = 2     # A song missing more than this many features is too patchy to score


def clean_data(df: pd.DataFrame) -> pd.DataFrame:
    """ Input a Spotify API dataframe and output a cleaned version that we can 
        easily use for our program."""
    
    missing = []
    for col in REQUIRED_COLS:
        if col not in df.columns:
            missing.append(col)
    if len(missing) > 0:
        return f"Missing Columns: {missing}"

    df = df[["track_name", "track_artist", "playlist_genre", "tempo", "key", 
                               "energy", "track_popularity", "danceability", "liveness"]]
    df = df.rename(columns={"track_name": "track", "track_artist": "artist",
                                              "playlist_genre": "genre", "track_popularity": "popularity"})
    df.index.name = "id"

    missing_count = df.isna().sum(axis=1)       # How many features each song is missing
    df = df.loc[missing_count <= MAX_MISSING]

    df = df.drop_duplicates(subset=["track", "artist"])  # One song can sit on several playlists

    df["popularity"] *= 0.01
    df["popularity"] = df["popularity"].astype(float).round(2)
    df["danceability"] = df["danceability"].round(2)
    df["liveness"] = df["liveness"].round(2)
    df["energy"] = df["energy"].round(2)
    df["tempo"] = df["tempo"].round()
    df["mixability"] = 0.0
    # print(df)
    return df


def main():
    popular_songs = pd.read_csv("data/popular_songs.csv")
    cleaned = clean_data(popular_songs)
    print(cleaned.head(5))

if __name__ == "__main__":
    main()
