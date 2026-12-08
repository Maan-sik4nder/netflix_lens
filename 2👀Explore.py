import requests
import streamlit as st
from utils import load_data, inject_netflix_css, set_bg_image

set_bg_image("bg.jpg")

st.set_page_config(page_title="Explore - NetflixLens", page_icon="🔍", layout="wide")
inject_netflix_css()

df = load_data()

TMDB_BASE_URL = "https://api.themoviedb.org/3"
TMDB_IMG_URL = "https://image.tmdb.org/t/p/w500"
PLACEHOLDER_IMG = "https://placehold.co/500x750/1f1f1f/E50914?text=No+Poster"

# ---------- Watch Later state ----------
# NOTE: st.session_state only persists for the current browser session.
# If you want the list to survive a full page refresh / different device,
# swap this for a small DB table or a per-user JSON/CSV file keyed by user id.
if "watch_later" not in st.session_state:
    st.session_state.watch_later = {}  # {title: {type, release_year, rating, description}}


def is_saved(title: str) -> bool:
    return title in st.session_state.watch_later


def toggle_watch_later(item):
    title = item["title"]
    if is_saved(title):
        del st.session_state.watch_later[title]
    else:
        st.session_state.watch_later[title] = {
            "type": item["type"],
            "release_year": item["release_year"],
            "rating": item["rating"],
            "description": item["description"],
        }


@st.cache_data(ttl=3600, show_spinner=False)
def fetch_tmdb_details(title: str, content_type: str):
    """Search TMDB for a title and return poster + rating info, or None if not found."""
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

    result = results[0]
    poster_path = result.get("poster_path")

    return {
        "poster_url": f"{TMDB_IMG_URL}{poster_path}" if poster_path else None,
        "vote_average": result.get("vote_average"),
        "tmdb_link": f"https://www.themoviedb.org/{search_type}/{result.get('id')}",
    }


st.markdown("## 🔍 Explore Titles")
st.write("Search for a title, or hit **Surprise Me** for a random pick.")

col_search, col_button = st.columns([4, 1])
with col_search:
    query = st.text_input("Search by title", placeholder="e.g. Stranger Things")
with col_button:
    st.write("")
    st.write("")
    surprise = st.button("🎲 Surprise Me")

if surprise:
    results = df.sample(5)
else:
    results = df[df["title"].str.contains(query, case=False, na=False)] if query else df.head(12)

st.caption(f"Showing {len(results):,} result(s)")

# ---------- Card-style layout ----------

st.markdown("""
<style>
.netflix-card {
    position: relative;
    background-color: #1f1f1f;
    border-radius: 12px;
    padding: 0;
    margin-bottom: 8px;
    border: 1px solid #333;
    overflow: hidden;
    transition: transform 0.35s ease, box-shadow 0.35s ease, border-color 0.35s ease;
    cursor: pointer;
}
.netflix-card .poster-wrap {
    overflow: hidden;
    border-radius: 12px 12px 0 0;
}
.netflix-card img {
    width: 100%;
    display: block;
    transition: transform 0.5s ease, filter 0.5s ease;
}
.netflix-card .card-body {
    padding: 14px 16px 16px 16px;
}
.netflix-card:hover {
    transform: translateY(-8px) scale(1.035);
    border-color: transparent;
    box-shadow:
        0 0 0 2px #E50914,
        0 0 25px 4px rgba(229, 9, 20, 0.65),
        0 0 55px 10px rgba(255, 140, 0, 0.35),
        0 20px 35px rgba(0, 0, 0, 0.55);
}
.netflix-card:hover img {
    transform: scale(1.08);
    filter: brightness(1.08) saturate(1.15);
}
.netflix-card:hover h4 {
    text-shadow: 0 0 10px rgba(229, 9, 20, 0.8);
}

/* Watch Later button styling */
div[data-testid="stButton"] > button {
    width: 100%;
    border-radius: 0 0 12px 12px;
    border: 1px solid #333;
    border-top: none;
    background-color: #1f1f1f;
    color: #ccc;
    margin-top: -16px;
    margin-bottom: 16px;
    transition: all 0.25s ease;
}
div[data-testid="stButton"] > button:hover {
    border-color: #E50914;
    color: #fff;
    background-color: #2a1315;
}
</style>
""", unsafe_allow_html=True)

# ---------- Sidebar: Watch Later panel ----------
with st.sidebar:
    st.markdown("### 📋 Watch Later")
    saved_count = len(st.session_state.watch_later)
    if saved_count == 0:
        st.caption("Nothing saved yet — tap **🔖 Watch Later** on any title to add it here.")
    else:
        st.caption(f"{saved_count} title(s) saved")
        for saved_title, saved_item in list(st.session_state.watch_later.items()):
            with st.container():
                c1, c2 = st.columns([4, 1])
                with c1:
                    st.markdown(f"**{saved_title}**")
                    st.caption(f"{saved_item['type']} · {saved_item['release_year']}")
                with c2:
                    if st.button("✕", key=f"remove_sidebar_{saved_title}", help="Remove from list"):
                        del st.session_state.watch_later[saved_title]
                        st.rerun()
        st.divider()

# ---------- Watch Later preview row on the page ----------
if st.session_state.watch_later:
    with st.expander(f"📋 My Watch Later List ({len(st.session_state.watch_later)})", expanded=False):
        wl_cols = st.columns(4)
        for idx, (wl_title, wl_item) in enumerate(st.session_state.watch_later.items()):
            with wl_cols[idx % 4]:
                st.markdown(f"**{wl_title}**")
                st.caption(f"🎬 {wl_item['type']} | 📅 {wl_item['release_year']} | 🔒 {wl_item['rating']}")
                if st.button("Remove", key=f"remove_expander_{wl_title}"):
                    del st.session_state.watch_later[wl_title]
                    st.rerun()

st.divider()

cols_per_row = 4
rows = [results.iloc[i:i + cols_per_row] for i in range(0, len(results), cols_per_row)]

for row_chunk in rows:
    cols = st.columns(cols_per_row)
    for col, (_, item) in zip(cols, row_chunk.iterrows()):
        with col:
            details = fetch_tmdb_details(item["title"], item["type"])
            poster_url = (details or {}).get("poster_url") or PLACEHOLDER_IMG

            rating_line = ""
            if details and details.get("vote_average"):
                rating_line = f"⭐ {details['vote_average']:.1f} | "

            tmdb_link = details.get("tmdb_link") if details else None
            title_html = (
                f'<a href="{tmdb_link}" target="_blank" style="color:#E50914; text-decoration:none;">{item["title"]}</a>'
                if tmdb_link else item["title"]
            )

            st.markdown(
                f"""
                <div class="netflix-card">
                    <div class="poster-wrap">
                        <img src="{poster_url}" />
                    </div>
                    <div class="card-body">
                        <h4 style="color:#E50914; margin-bottom:4px; transition: text-shadow 0.35s ease;">{title_html}</h4>
                        <p style="color:#aaa; margin:0;">{rating_line}🎬 {item['type']} | 📅 {item['release_year']} | 🔒 {item['rating']}</p>
                        <p style="color:#ccc; margin:6px 0 0 0;">{str(item['description'])[:120]}...</p>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

            saved = is_saved(item["title"])
            btn_label = "✅ In Watch Later" if saved else "🔖 Watch Later"
            if st.button(btn_label, key=f"wl_{item['title']}_{item.name}"):
                toggle_watch_later(item)
                st.rerun()