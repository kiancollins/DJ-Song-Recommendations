import streamlit as st
import pandas as pd
import numpy as np
from src.clean_dataset import *
from src.mixability import *


@st.cache_data
def load_library(path: str) -> pd.DataFrame:
    """ Read a library CSV off disk. Cached, because Streamlit reruns this
        whole script on every interaction and these files are ~2MB. """
    return pd.read_csv(path)


def select_library(path: str):
    """ Set the chosen library, and clear anything left over from a previous one. """
    st.session_state.data = load_library(path)
    st.session_state.pop("df", None)        # Cleaned frame gets rebuilt below
    st.session_state.pop("played", None)    # Played songs belong to the old library


st.title("DJ Song Recommendation")

if "data" not in st.session_state:      # Holds the raw (uncleaned) dataframe
    st.session_state.data = None

# Select a dataset
st.subheader("Select Music Library to Use")
if st.button("Popular Songs Dataset"):
    select_library("data/popular_songs.csv")
if st.button("Alternative Songs Dataset"):
    select_library("data/alternative.csv")

# Nothing picked yet, so there is nothing to clean or show
data = st.session_state.data
if data is None:
    st.info("Pick a music library above to get started")
    st.stop()

df = clean_data(data)

if not isinstance(df, pd.DataFrame):
    st.error(df)        # Check output of df because an error will return a string
    st.stop()

st.success("Music library ready to use")
st.dataframe(df)                        # Display dataframe
st.session_state.df = df                # Set df in the session state (use for the next page)

if st.button("Next →"):
    st.switch_page("st_pages/st_main.py")   # "Next" button to move to the main part of program
