import streamlit as st
import pandas as pd
import os
from datetime import datetime
from utils import inject_netflix_css, set_bg_image


set_bg_image("bg.jpg")

st.set_page_config(page_title="Contact - NetflixLens", page_icon="📩", layout="wide")
inject_netflix_css()

if "show_form" not in st.session_state:
    st.session_state.show_form = False
if "name_error" not in st.session_state:
    st.session_state.name_error = False
if "email_error" not in st.session_state:
    st.session_state.email_error = False


# ── Function to save message ──
def save_message(name, email, message):
    new_msg = {
        "Name": name,
        "Email": email,
        "Message": message,
        "Date": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    if os.path.exists("messages.csv") and os.path.getsize("messages.csv") > 0:
        df = pd.read_csv("messages.csv")
        new_row = pd.DataFrame([new_msg])
        df = pd.concat([df, new_row], ignore_index=True)
    else:
        df = pd.DataFrame([new_msg])

    df.to_csv("messages.csv", index=False)


# ---------- Styling ----------
st.markdown("""
<style>
.contact-hero {
    text-align: center;
    padding: 40px 20px 30px 20px;
    margin-bottom: 10px;
}
.contact-hero h1 {
    font-size: 2.6em;
    background: linear-gradient(90deg, #E50914, #ff8a00, #E50914);
    background-size: 200% auto;
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
    background-clip: text;
    animation: shine 4s linear infinite;
    margin-bottom: 6px;
}
.contact-hero p {
    color: #bbb;
    font-size: 1.05em;
}
@keyframes shine {
    to { background-position: 200% center; }
}

/* Contact us button */
div.stButton > button {
    background: linear-gradient(90deg, #E50914, #b20710);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 26px;
    font-weight: 600;
    letter-spacing: 0.5px;
    transition: all 0.3s ease;
    box-shadow: 0 0 0 rgba(229, 9, 20, 0);
}
div.stButton > button:hover {
    transform: translateY(-2px) scale(1.03);
    box-shadow: 0 0 18px 3px rgba(229, 9, 20, 0.6), 0 0 35px 8px rgba(255, 140, 0, 0.25);
    color: white;
    border: none;
}

/* Form submit button */
div.stFormSubmitButton > button {
    background: linear-gradient(90deg, #E50914, #ff8a00);
    color: white;
    border: none;
    border-radius: 8px;
    padding: 10px 30px;
    font-weight: 700;
    letter-spacing: 0.5px;
    width: 100%;
    transition: all 0.3s ease;
}
div.stFormSubmitButton > button:hover {
    transform: translateY(-2px) scale(1.02);
    box-shadow: 0 0 20px 4px rgba(229, 9, 20, 0.65), 0 0 40px 10px rgba(255, 140, 0, 0.3);
}

/* Form card */
div[data-testid="stForm"] {
    background: #1a1a1a;
    border: 1px solid #333;
    border-radius: 14px;
    padding: 30px 30px 15px 30px;
    box-shadow: 0 10px 30px rgba(0,0,0,0.5);
    transition: box-shadow 0.4s ease, border-color 0.4s ease;
}
div[data-testid="stForm"]:hover {
    border-color: rgba(229, 9, 20, 0.4);
    box-shadow: 0 10px 40px rgba(229, 9, 20, 0.15);
}

/* Text inputs / textarea glow on focus */
div[data-testid="stTextInput"] input,
div[data-testid="stTextArea"] textarea {
    background-color: #111 !important;
    color: #eee !important;
    border: 1px solid #444 !important;
    border-radius: 8px !important;
    transition: box-shadow 0.3s ease, border-color 0.3s ease;
}
div[data-testid="stTextInput"] input:focus,
div[data-testid="stTextArea"] textarea:focus {
    border-color: #E50914 !important;
    box-shadow: 0 0 10px 2px rgba(229, 9, 20, 0.5) !important;
}

/* About card */
.about-card {
    background: #1a1a1a;
    border: 1px solid #333;
    border-radius: 14px;
    padding: 24px 28px;
    margin-top: 20px;
    transition: box-shadow 0.4s ease, border-color 0.4s ease, transform 0.3s ease;
}
.about-card:hover {
    transform: translateY(-4px);
    border-color: rgba(229, 9, 20, 0.4);
    box-shadow: 0 12px 30px rgba(229, 9, 20, 0.18);
}
</style>
""", unsafe_allow_html=True)

# ---------- Hero ----------
st.markdown(
    """
    <div >
        <h1>📩 Contact Us</h1>
        <p>Have feedback or questions about this project? Send a message below.</p>
    </div>
    """,
    unsafe_allow_html=True,
)

col_a, col_b, col_c = st.columns([1, 1, 1])
with col_b:
    if st.button("✉️ Contact us", use_container_width=True):
        st.session_state.show_form = True

if st.session_state.show_form:
    _, form_col, _ = st.columns([1, 2, 1])
    with form_col:
        with st.form("contact_form"):
            st.subheader("Send a Message")

            name = st.text_input("Your Name", placeholder="e.g. Sikander Singh")
            if st.session_state.name_error:
                st.markdown(":red[⚠️ Name is required]")

            email = st.text_input("Email", placeholder="e.g. sik4nder@gmail.com")
            if st.session_state.email_error:
                st.markdown(":red[⚠️ Email is required]")

            message = st.text_area("Message", placeholder="Type your message here...")

            submitted = st.form_submit_button("🚀 Send")

            if submitted:
                st.session_state.name_error = not name
                st.session_state.email_error = not email

                if not name or not email:
                    st.rerun()
                else:
                    save_message(name, email, message)
                    st.success("Message sent successfully! ✅")
                    st.session_state.show_form = False

st.divider()

st.markdown(
    """
    <div class="about-card">
        <h3 style="color:#E50914; margin-top:0;">ℹ️ About this Project</h3>
        <p style="color:#ccc; margin-bottom:0;">
            <strong>NetflixLens</strong> is a data analysis project built with Streamlit, Pandas, and Plotly,
            using the public Netflix Movies &amp; TV Shows dataset.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)