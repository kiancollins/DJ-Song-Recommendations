# Song Recommendation Tool for DJs

A Streamlit app that scores every song in a library by how well it would mix out of the
tracki you are currently playing, then sorts the library by that score. Pick a track, and the
list reorders itself around it.

## Why these features

**Here are the main things I consider when choosing what song to play next:**

1) Tempo: For most transitions you want to keep a similar tempo. If the tempo of the next song is very different from the current, you are forced to speed up/slow down the current song which can be noticable to people. When DJing, I usually sort my songs by bpm.

2) Key: Matching the key, or finding a song in a similar key will help your transition sound much cleaner. Most of the time, people won't really notice or care, but its still something to consider when making a transition.

3) Energy: A slight change in energy between songs is fine, but an abrupt switch up might throw people off.

4) Popularity: Sometimes popularity is all you need. If people like a song, they probably won't even care how good your mix is.

5) Genre: DJs typically stay within one genre or a few similar genres while mixing.

## How the mixability score works

The score splits into two halves, because the features do two different jobs.

**Closeness** asks how near a candidate is to the song playing now:

| Feature | Weight | How it is scored |
| --- | --- | --- |
| Tempo | 0.45 | Banded, not linear (see below) |
| Key | 0.35 | Distance around the 12-key wheel |
| Energy | 0.10 | `1 - abs(difference)` |

**Ranking** asks how good the candidate is on its own, regardless of what is currently playing:

| Feature | Weight |
| --- | --- |
| Popularity | 0.60 |
| Danceability | 0.35 |
| Liveness | 0.05 |

The two combine as `(0.6 x closeness) + (0.4 x ranking)`.

### Tempo is banded

A linear tempo score would treat 1 bpm and 3 bpm apart as meaningfully different, and they
are not. Anything close enough to beatmatch scores the same:

| Difference | Score |
| --- | --- |
| <= 3 bpm | 1.0 |
| <= 5 bpm | 0.7 |
| <= 7 bpm | 0.5 |
| <= 10 bpm | 0.2 |
| more | 0.0 |

### Key is a wheel

Key runs 0-11, so it wraps: 0 and 11 are neighbours, not opposites. The distance is
`min(difference, 12 - difference)`, which maxes out at 6, and the score is that distance
scaled to 0-1.

Genre is shown in the tables but is not part of the score, since I found a lot of mis-categorization that could skew the mixability results.

## Running it

```
pip install -r requirements.txt
streamlit run app.py
```

Then pick a library, press **Next**, and enter a track and artist to play.

The entry point is `app.py`, and the terminal command is `streamlit run app.py`

Running `streamlit run st_pages/st_main.py` directly will not work, because the pages are declared through `st.navigation`.

## Project layout

```
app.py                  Entry point: declares the two pages
st_pages/
    st_library.py       Pick one of the two song libraries
    st_main.py          Enter a song, see the library resorted around it
src/
    clean_dataset.py    Cut a raw Spotify export down to the 9 columns used here
    mixability.py       The scoring functions
    sort_songs.py       Score a whole library and sort it
    get_song.py         Find a song from a typed track and artist
    utils.py            Name normalizing and character matching
data/                   The two song libraries
```

## Data

Both libraries come from one Kaggle dataset, collated from the Spotify API. It holds audio
features (tempo, key, energy, danceability, liveness) alongside track and artist names.

> **[Spotify Music Dataset](https://www.kaggle.com/datasets/solomonameh/spotify-music-dataset)**
> by Solomon Ameh. Database: Open Database License (ODbL) v1.0,
> Contents: Database Contents License (DbCL) v1.0. Accessed 2025-01-07.

The CSVs here are that dataset's two files, renamed:

| In this repo | In the dataset | Rows after cleaning |
| --- | --- | --- |
| `data/popular_songs.csv` | `high_popularity_spotify_data.csv` | 1420 |
| `data/alternative.csv` | `low_popularity_spotify_data.csv` | 3097 |

The split is on Spotify's own popularity score: the first file holds songs scoring above
68, the second everything below. They are otherwise identical in shape, which is why
either can go through the same `clean_data`. Note that `clean_data` drops any song missing more than two features, and drops duplicates, so the row counts above are lower than the original csvs.

Note that Spotify deprecated the `audio_features` endpoint for new apps in November 2024,
so these Kaggle snapshots are the practical way to get this data now.




