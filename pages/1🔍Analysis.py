import streamlit as st
import pandas as pd
import plotly.express as px
import plotly
from utils import load_data, inject_netflix_css, NETFLIX_RED,set_bg_image
set_bg_image("bg.jpg")

st.set_page_config(page_title="Analysis - NetflixLens", page_icon="📊", layout="wide")
inject_netflix_css()

df = load_data()

st.markdown("📊 Analysis")
st.write("Filter the dataset from the sidebar and explore the charts below.")

# ---------- Sidebar filters ----------
with st.sidebar:
    st.header("🎬 Filters")

    content_type = st.selectbox("Type", ["All", "Movie", "TV Show"])

    min_year, max_year = int(1997), int(df["release_year"].max())
    year_range = st.slider("Release Year", min_year, max_year, (2010, max_year))

    top_genres = df["main_genre"].value_counts().head(15).index.tolist()
    genre_filter = st.multiselect("Genre", top_genres)

    top_countries = df["main_country"].value_counts().head(15).index.tolist()
    country_filter = st.multiselect("Country", top_countries)

# ---------- Apply filters ----------
filtered = df.copy()

if content_type != "All":
    filtered = filtered[filtered["type"] == content_type]

filtered = filtered[
    (filtered["release_year"] >= year_range[0]) & (filtered["release_year"] <= year_range[1])
]

if genre_filter:
    filtered = filtered[filtered["main_genre"].isin(genre_filter)]

if country_filter:
    filtered = filtered[filtered["main_country"].isin(country_filter)]

st.caption(f"Showing **{len(filtered):,}** titles matching your filters (out of {len(df):,} total)")

if len(filtered) == 0:
    st.warning("No titles match these filters. Try widening your selection.")
    st.stop()

# ---------- Charts ----------
tab1, tab2, tab3, tab4 = st.tabs(["📈 Trend", "🎭 Genres", "🌍 Countries", "🔒 Ratings"])

with tab1:
    yearly = filtered.groupby("release_year").size().reset_index(name="count")
    fig = px.line(
        yearly, x="release_year", y="count",
        title="Titles Released per Year", markers=True,
        color_discrete_sequence=[NETFLIX_RED],
    )
    fig.update_layout(template="plotly_dark")
    st.plotly_chart(fig, use_container_width=True)
    type_counts = df['type'].value_counts().reset_index()
    type_counts.columns = ['type', 'count']

    type_counts = filtered["type"].value_counts().reset_index()
    type_counts.columns = ["type", "count"]
    type_count = pd.DataFrame(type_counts)

    fig = px.treemap(
    type_count,
    path=['type'],
    values='count',
    title="Type Distribution Treemap",
    color_discrete_sequence=[NETFLIX_RED, "#000000"]
    
)
    fig.update_traces(
    textinfo="label+value+percent root",
    marker=dict(line=dict(color="white", width=2))
    )
    color_discrete_sequence=["#E50914", "#1F77B4"]

st.plotly_chart(fig, use_container_width=True)

with tab2:
    genre_counts = filtered["main_genre"].value_counts().head(10).reset_index()
    genre_counts.columns = ["genre", "count"]
    fig3 = px.bar(
        genre_counts, x="count", y="genre", orientation="h",
        title="Top 10 Genres", color="count",
        color_continuous_scale=["#333333", NETFLIX_RED],
    )
    fig3.update_layout(template="plotly_dark", yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig3, use_container_width=True)

with tab3:
    country_counts = filtered[filtered["main_country"] != "Unknown"]["main_country"].value_counts().head(15).reset_index()
    country_counts.columns = ["country", "count"]
    fig4 = px.bar(
        country_counts, x="count", y="country", orientation="h",
        title="Top 15 Countries by Title Count", color="count",
        color_continuous_scale=["#333333", NETFLIX_RED],
    )
    fig4.update_layout(template="plotly_dark", yaxis={"categoryorder": "total ascending"})
    st.plotly_chart(fig4, use_container_width=True)

    map_df = filtered[filtered["main_country"] != "Unknown"]["main_country"].value_counts().reset_index()
    map_df.columns = ["country", "count"]
    fig5 = px.choropleth(
        map_df, locations="country", locationmode="country names",
        color="count", title="Global Distribution of Titles",
        color_continuous_scale=["#1f1f1f", NETFLIX_RED],
    )
    fig5.update_layout(template="plotly_dark", geo=dict(bgcolor="#141414"))
    st.plotly_chart(fig5, use_container_width=True)

with tab4:
    rating_counts = filtered["rating"].value_counts().reset_index()
    rating_counts.columns = ["rating", "count"]
    fig6 = px.bar(
        rating_counts, x="rating", y="count",
        title="Ratings Distribution", color="count",
        color_continuous_scale=["#333333", NETFLIX_RED],
    )
    fig6.update_layout(template="plotly_dark")
    st.plotly_chart(fig6, use_container_width=True)
