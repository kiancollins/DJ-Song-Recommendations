import streamlit as st
import pandas as pd
import numpy as np
from src.clean_dataset import *
from src.mixability import *
from src.get_song import *
from src.utils import *
from src.sort_songs import *

st.title("DJ Song Recommendation")
st.text("'All Songs' displays the selected music library. Use 'Song Search' to play a song.")
st.text("When a song is entered, it will be added to the top of the 'Played Songs' table. " \
"The 'All Songs' library will be sorted by highest mixability each time a song is played.")


df = st.session_state.get("df")             # Grab the all songs dataframe from last page/run
if df is None:
    st.error("Select a music library first")
    st.stop()

if "played" not in st.session_state:
    st.session_state.played = pd.DataFrame(columns=df.columns)

played = st.session_state.played


st.subheader("All Songs")
st.dataframe(df)

st.subheader("Song Search")
with st.form("song_search", clear_on_submit=True):   # A form runs once per submit, and
    track = st.text_input("Track Name", "")          # Enter in either box submits it
    artist = st.text_input("Artist Name", "")
    entered = st.form_submit_button("Enter")

st.subheader("Played Songs")
st.text("The most recently played song will appear at the top")
st.dataframe(played)


if entered:
    if not track.strip() or not artist.strip():     # Need both halves to search on
        st.warning("Enter both a track name and an artist")
    else:
        match, idx = get_song(track, artist, df)
        song = df.loc[idx]

        df, played = run_mixability_scores(song, df, played)

        st.session_state.df = df
        st.session_state.played = played

        st.rerun()      # Draw the tables above again, now that the song has been played
