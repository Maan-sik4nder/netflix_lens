import streamlit as st
import time

# Total on-screen time = reveal + hold + fade. Keep hold_seconds a touch
# longer than this so the fade-out fully finishes before the splash clears.
REVEAL_DURATION = 1.6   # seconds — letters converge + glow builds
HOLD_DURATION = 0.6     # seconds — settled, steady glow
FADE_DURATION = 0.6     # seconds — whole screen fades to black/transparent


def show_splash(app_name: str = "NetflixLens", hold_seconds: float = None):
    """
    Full-screen animated splash intro, shown once per session.
    Smooth single-direction reveal (letters converge + glow builds),
    a steady hold, then a fade-out. No bounce/zoom-out.

    Call this at the very top of your main entry file (e.g. Home.py),
    before any other st.* calls that render page content.
    """
    if st.session_state.get("splash_shown"):
        return

    total_duration = REVEAL_DURATION + HOLD_DURATION + FADE_DURATION
    if hold_seconds is None:
        hold_seconds = total_duration + 0.2  # small buffer

    fade_delay = REVEAL_DURATION + HOLD_DURATION

    splash = st.empty()

    with splash.container():
        st.markdown(
            f"""
            <style>
            #splash-wrap {{
                position: fixed;
                top: 0; left: 0;
                width: 100vw; height: 100vh;
                background: #000;
                display: flex;
                align-items: center;
                justify-content: center;
                z-index: 9999;
                animation: splashFadeOut {FADE_DURATION}s ease-in {fade_delay}s forwards;
            }}
            #splash-logo {{
                position: relative;
                font-family: 'Arial Black', Helvetica, sans-serif;
                font-weight: 900;
                font-size: 4rem;
                color: #E50914;
                opacity: 0;
                letter-spacing: 18px;
                transform: scale(0.92);
                animation: splashReveal {REVEAL_DURATION}s cubic-bezier(0.22, 0.7, 0.32, 1) forwards;
                text-align: center;
                overflow: hidden;
                white-space: nowrap;
            }}
            #splash-logo::after {{
                content: "";
                position: absolute;
                top: 0; left: -60%;
                width: 40%; height: 100%;
                background: linear-gradient(
                    100deg,
                    transparent 0%,
                    rgba(255, 255, 255, 0.55) 50%,
                    transparent 100%
                );
                transform: skewX(-20deg);
                animation: splashSweep 0.9s ease-out {REVEAL_DURATION}s 1;
            }}
            @keyframes splashReveal {{
                0% {{
                    opacity: 0;
                    letter-spacing: 18px;
                    transform: scale(0.92);
                    text-shadow: 0 0 0px rgba(229, 9, 20, 0);
                }}
                65% {{
                    opacity: 1;
                    letter-spacing: 2px;
                    transform: scale(1);
                    text-shadow:
                        0 0 20px rgba(229, 9, 20, 0.85),
                        0 0 46px rgba(229, 9, 20, 0.5);
                }}
                100% {{
                    opacity: 1;
                    letter-spacing: 2px;
                    transform: scale(1);
                    text-shadow:
                        0 0 14px rgba(229, 9, 20, 0.7),
                        0 0 32px rgba(229, 9, 20, 0.4);
                }}
            }}
            @keyframes splashSweep {{
                0%   {{ left: -60%; }}
                100% {{ left: 120%; }}
            }}
            @keyframes splashFadeOut {{
                0%   {{ opacity: 1; }}
                100% {{ opacity: 0; }}
            }}
            header[data-testid="stHeader"] {{ display: none; }}
            section[data-testid="stSidebar"] {{ display: none; }}
            </style>

            <div id="splash-wrap">
                <div id="splash-logo">{app_name}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    time.sleep(hold_seconds)
    splash.empty()
    st.session_state.splash_shown = True
    st.rerun()