import requests
import streamlit as st
from utils import load_data

TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMG_URL = "https://image.tmdb.org/t/p/w500"
PLACEHOLDER_IMG = "https://placehold.co/500x750/1f1f1f/E50914?text=No+Poster"


def get_trending_titles(df, content_type: str = "All", limit: int = 10):
    """Pick 'trending' titles from the local dataset.

    Trending here = most recently released titles (highest release_year),
    optionally filtered by type. All selection logic stays dataset-driven —
    TMDB is only used afterwards to fetch a poster image for display.
    """
    trending = df.copy()

    if content_type != "All":
        trending = trending[trending["type"] == content_type]

    trending = trending.sort_values("release_year", ascending=False)
    return trending.head(limit)


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_poster_url(title: str, content_type: str):
    """Look up just the poster image for a title on TMDB. Returns None if unavailable."""
    try:
        api_key = st.secrets["TMDB_API_KEY"]
    except Exception:
        return None

    search_type = "tv" if content_type == "TV Show" else "movie"
    url = f"{TMDB_BASE_URL}/search/{search_type}"
    params = {"api_key": api_key, "query": title, "language": "en-US"}

    try:
        response = requests.get(url, params=params, timeout=8)
        response.raise_for_status()
        results = response.json().get("results", [])
    except Exception:
        return None

    if not results:
        return None

    poster_path = results[0].get("poster_path")
    return f"{TMDB_IMG_URL}{poster_path}" if poster_path else None


def show_trending_movies(content_type: str = "All", limit: int = 10):
    """Render trending titles from the dataset as Netflix-style cards with posters."""
    st.markdown("## 🔥 Trending Right Now")

    df = load_data()
    titles = get_trending_titles(df, content_type=content_type, limit=limit)

    if titles.empty:
        st.info("No titles found.")
        return

    st.markdown("""
    <style>
    .trending-card {
        position: relative;
        background-color: #1f1f1f;
        border-radius: 12px;
        padding: 0;
        margin-bottom: 16px;
        border: 1px solid #333;
        overflow: hidden;
        cursor: pointer;
        transition: transform 0.35s ease, box-shadow 0.35s ease, border-color 0.35s ease;
    }
    .trending-card .poster-wrap {
        overflow: hidden;
        border-radius: 12px 12px 0 0;
    }
    .trending-card img {
        width: 100%;
        display: block;
        aspect-ratio: 2 / 3;
        object-fit: cover;
        transition: transform 0.5s ease, filter 0.5s ease;
    }
    .trending-card .card-body {
        padding: 12px 14px 14px 14px;
    }
    .trending-card:hover {
        transform: translateY(-8px) scale(1.035);
        border-color: transparent;
        box-shadow:
            0 0 0 2px #E50914,
            0 0 25px 4px rgba(229, 9, 20, 0.65),
            0 0 55px 10px rgba(255, 140, 0, 0.35),
            0 20px 35px rgba(0, 0, 0, 0.55);
    }
    .trending-card:hover img {
        transform: scale(1.08);
        filter: brightness(1.08) saturate(1.15);
    }
    .trending-card:hover h5 {
        text-shadow: 0 0 10px rgba(229, 9, 20, 0.8);
    }
    </style>
    """, unsafe_allow_html=True)

    cols_per_row = 5
    rows = [titles.iloc[i:i + cols_per_row] for i in range(0, len(titles), cols_per_row)]

    for row_chunk in rows:
        cols = st.columns(cols_per_row)
        for col, (_, item) in zip(cols, row_chunk.iterrows()):
            with col:
                poster_url = fetch_poster_url(item["title"], item["type"]) or PLACEHOLDER_IMG

                st.markdown(
                    f"""
                    <div class="trending-card">
                        <div class="poster-wrap">
                            <img src="{poster_url}" />
                        </div>
                        <div class="card-body">
                            <h5 style="color:#E50914; margin:0 0 6px 0; transition: text-shadow 0.35s ease;">{item['title']}</h5>
                            <p style="color:#aaa; margin:0;">
                                🎬 {item['type']} | 📅 {item['release_year']}
                            </p>
                            <p style="color:#aaa; margin:4px 0 0 0;">
                                🔒 {item['rating']}
                            </p>
                            <p style="color:#ccc; margin:8px 0 0 0; font-size:0.85em;">
                                {str(item['description'])[:90]}...
                            </p>
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )


if __name__ == "__main__":
    show_trending_movies()