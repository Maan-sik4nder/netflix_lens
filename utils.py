import pandas as pd
import streamlit as st
import base64

NETFLIX_RED = "#E50914"
NETFLIX_BLACK = "#141414"

def set_bg_image(image_file):
    with open(image_file, "rb") as f:
        data = base64.b64encode(f.read()).decode()
    st.markdown(f"""
        <style>
        .stApp {{
            background-image: 
                linear-gradient(rgba(0,0,0,0.10), rgba(0,0,0,0.10)),
                url("data:image/jpg;base64,{data}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
    """, unsafe_allow_html=True)


@st.cache_data
def load_data():
    """Load and clean the Netflix titles dataset. Cached so it only runs once."""
    df = pd.read_csv("netflix_titles.csv")

    # Fill missing values so filters/groupby don't break
    df["director"] = df["director"].fillna("Unknown")
    df["cast"] = df["cast"].fillna("Unknown")
    df["country"] = df["country"].fillna("Unknown")
    df["rating"] = df["rating"].fillna("Not Rated")
    df["duration"] = df["duration"].fillna("Unknown")

    # Parse date_added into a real datetime
    df["date_added"] = pd.to_datetime(df["date_added"], errors="coerce")
    df["year_added"] = df["date_added"].dt.year

    # Some rows have multiple countries/genres separated by commas -> take the first for simple grouping
    df["main_country"] = df["country"].apply(lambda x: x.split(",")[0].strip())
    df["main_genre"] = df["listed_in"].apply(lambda x: x.split(",")[0].strip())

    return df





def inject_netflix_css():
    """Injects Netflix-themed CSS across the app."""
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-color: {set_bg_image("bg.jpg")};
        }}
        section[data-testid="stSidebar"] {{
            background-color: #000000;
        }}
        h1, h2, h3 {{
            color: white;
        }}
        .accent {{
            color: {NETFLIX_RED};
            font-weight: 700;
        }}
        div[data-testid="stMetric"] {{
            background-color: #1f1f1f;
            border-radius: 10px;
            padding: 12px;
            border: 1px solid #333;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )
