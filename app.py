import streamlit as st

# Entrypoint for the whole app: run with `streamlit run app.py`
# The pages themselves live next to this file and are declared below.

st.set_page_config(page_title="DJ Song Recommendations", layout="wide")

LIBRARY_PAGE = st.Page(
    "st_pages/st_library.py",
    title="Select Music Library",
    icon=":material/library_music:",
    default=True,                 # First page shown on load
)

MAIN_PAGE = st.Page(
    "st_pages/st_main.py",
    title="Recommendations",
    icon=":material/queue_music:",
)

PAGES = [LIBRARY_PAGE, MAIN_PAGE]

st.navigation(PAGES).run()        # Build the sidebar nav and run the selected page
