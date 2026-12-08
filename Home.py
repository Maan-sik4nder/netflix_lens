import streamlit as st
from utils import load_data ,NETFLIX_RED,set_bg_image,inject_netflix_css
from spalsh import show_splash

set_bg_image("bg.jpg")

st.set_page_config(page_title="NetflixLens", page_icon="🔍", layout="wide")
inject_netflix_css()
show_splash("NetflixLens") 
df = load_data()

st.markdown(
    f"<h1>Welcome To <span class='accent'>NetflixLens</span> 🔍</h1>",
    unsafe_allow_html=True,
)
st.write(
    "Explore Netflix's catalog of **movies** and **TV shows** with interactive "
    "analysis, search, astreamnd insights 🍿. Use the sidebar to navigate between pages."
)

st.divider()

# ---- Quick stats cards ----
col1, col2, col3, col4 = st.columns(4)


total_titles = len(df)
total_movies = (df["type"] == "Movie").sum()
total_shows = (df["type"] == "TV Show").sum()
total_countries = df["main_country"].nunique()

col1.metric("Total Titles", f"{total_titles:,}")
col2.metric("Movies", f"{total_movies:,}")
col3.metric("TV Shows", f"{total_shows:,}")
col4.metric("Countries", f"{total_countries:,}")

st.divider()

st.subheader("📋 Dataset Preview")
st.dataframe(
    df[["title", "type", "release_year", "rating", "duration", "main_country", "listed_in"]],
    use_container_width=True,
    height=400,
)

st.write("👉 Head to these pages to get started:")

a_col1, a_col2 = st.columns(2)

with a_col1:
    st.page_link("pages/1🔍Analysis.py", label=" Analysis — Charts & Insights", icon="📊")

with a_col2:
    st.page_link("pages/2👀Explore.py", label=" Explore — Search Titles", icon="🔍")

st.markdown("### More reasons to explore NetflixLens")

col1, col2, col3, col4 = st.columns(4)

card_style = """
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    border-radius: 12px;
    padding: 24px;
    height: 200px;
    border: 1px solid #333;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
"""
st.markdown("""
<style>
.netflix-card {
    transition: transform 0.2s ease, box-shadow 0.2s ease;
}
.netflix-card:hover {
    transform: scale(1.03);
    box-shadow: 0 8px 20px rgba(229, 9, 20, 0.4);
    cursor: pointer;
}
.markdown:hover{
    transform: scale(1.03);
    box-shadow: 0 8px 20px rgba(229, 9, 20, 0.4);
    cursor: pointer;
}
</style>
""", unsafe_allow_html=True)

with col1:
    st.markdown(f"""
        <div  class="netflix-card" style="{card_style}">
            <div>
                <h4 style="color:white; margin:0;">📊 Deep Analysis</h4>
                <p style="color:#aaa; font-size:14px;">Explore trends, genres, ratings and countries with interactive charts.</p>
            </div>
            <div style="text-align:right; font-size:36px;">📈</div>
        </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
        <div class="netflix-card" style="{card_style}">
            <div>
                <h4 style="color:white; margin:0;">🔍 Search Titles</h4>
                <p style="color:#aaa; font-size:14px;">Find any movie or TV show with our smart search feature.</p>
            </div>
            <div style="text-align:right; font-size:36px;">🍿</div>
        </div>
    """, unsafe_allow_html=True)

with col3:
    st.markdown(f"""
        <div class="netflix-card" style="{card_style}">
            <div>
                <h4 style="color:white; margin:0;">🌍 Global View</h4>
                <p style="color:#aaa; font-size:14px;">See which countries produce the most content with a world map.</p>
            </div>
            <div style="text-align:right; font-size:36px;">🗺️</div>
        </div>
    """, unsafe_allow_html=True)

with col4:
    st.markdown(f"""
        <div class="netflix-card" style="{card_style}">
            <div>
                <h4  style="color:white; margin:0;)><a  href="st.page_link("pages/1🔍Analysis.py",label="goto analysis tab">🎲 Surprise Me</a></h4>
                <p style="color:#aaa; font-size:14px;">Get a random title recommendation with one click.</p>
            </div>
            <div style="text-align:right; font-size:36px;">🎬</div>
        </div>

    """, unsafe_allow_html=True
    
    )
