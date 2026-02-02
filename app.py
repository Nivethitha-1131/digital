import streamlit as st
import os
from src.camera import capture_image
from src.predict import detect_physical_damage
from src.explain import explain_result

# -------------------------------------------------
# PAGE CONFIG
# -------------------------------------------------
st.set_page_config(
    page_title="Digital QC Twin",
    layout="centered"
)

# -------------------------------------------------
# SESSION STATE
# -------------------------------------------------
if "theme" not in st.session_state:
    st.session_state.theme = "light"

if "page" not in st.session_state:
    st.session_state.page = "home"

if "last_capture" not in st.session_state:
    st.session_state.last_capture = None

# -------------------------------------------------
# THEME TOGGLE (TOP RIGHT)
# -------------------------------------------------
_, col_toggle = st.columns([9, 1])
with col_toggle:
    is_dark = st.toggle("🌙", value=(st.session_state.theme == "dark"))
    st.session_state.theme = "dark" if is_dark else "light"

# -------------------------------------------------
# THEME VARIABLES
# -------------------------------------------------
if st.session_state.theme == "dark":
    BG = "#0e1117"
    CARD = "#161b22"
    TEXT = "#e6edf3"
    SUBTEXT = "#9ba3b4"
    GOOD_BG = "#123d2a"
    GOOD_TXT = "#7ee2b8"
    BAD_BG = "#3d1a1a"
    BAD_TXT = "#ff8b8b"

    BTN_BG = "#0e1117"
    BTN_TEXT = "#e6edf3"
    BTN_BORDER = "#30363d"
else:
    BG = "#f7f9fc"
    CARD = "#ffffff"
    TEXT = "#111827"
    SUBTEXT = "#6b7280"
    GOOD_BG = "#e6f4ea"
    GOOD_TXT = "#137333"
    BAD_BG = "#fdecea"
    BAD_TXT = "#b91c1c"

    BTN_BG = "#ffffff"
    BTN_TEXT = "#111827"
    BTN_BORDER = "#d1d5db"

# -------------------------------------------------
# GLOBAL CSS (FULL UI CONTROL)
# -------------------------------------------------
st.markdown(f"""
<style>
/* App background */
.stApp {{
    background-color: {BG};
    color: {TEXT};
}}

/* Text */
h1, h2, h3, h4, h5, h6, p, span, label {{
    color: {TEXT} !important;
}}

/* Cards */
.card {{
    background-color: {CARD};
    padding: 26px;
    border-radius: 18px;
    box-shadow: 0 10px 28px rgba(0,0,0,0.12);
    margin-bottom: 26px;
}}

/* Titles */
.main-title {{
    font-size: 42px;
    font-weight: 800;
    text-align: center;
}}

.subtitle {{
    font-size: 16px;
    text-align: center;
    color: {SUBTEXT};
    margin-bottom: 35px;
}}

/* Status badges */
.good {{
    background-color: {GOOD_BG};
    color: {GOOD_TXT};
    padding: 16px;
    border-radius: 12px;
    font-weight: 600;
    text-align: center;
}}

.bad {{
    background-color: {BAD_BG};
    color: {BAD_TXT};
    padding: 16px;
    border-radius: 12px;
    font-weight: 600;
    text-align: center;
}}

/* Buttons (FIXED FOR LIGHT & DARK) */
.stButton > button {{
    background-color: {BTN_BG};
    color: {BTN_TEXT} !important;
    border: 1px solid {BTN_BORDER};
    border-radius: 12px;
    padding: 10px 22px;
    font-size: 15px;
    font-weight: 600;
    transition: all 0.2s ease-in-out;
}}

.stButton > button:hover {{
    opacity: 0.9;
    transform: translateY(-1px);
}}

.stButton > button:focus {{
    box-shadow: none;
    outline: none;
}}

/* Hide footer */
footer {{visibility: hidden;}}
</style>
""", unsafe_allow_html=True)

# =================================================
# PAGE 1 — HOME
# =================================================
if st.session_state.page == "home":

    st.markdown('<div class="main-title">🧪 Digital QC Twin</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">An AI-powered virtual quality inspector for FMCG packaging</div>',
        unsafe_allow_html=True
    )

    st.write("")
    if st.button("🚀 Start Quality Inspection"):
        st.session_state.page = "inspect"
        st.rerun()

# =================================================
# PAGE 2 — INSPECTION
# =================================================
elif st.session_state.page == "inspect":

    st.markdown('<div class="main-title">Quality Inspection</div>', unsafe_allow_html=True)
    st.markdown(
        '<div class="subtitle">Capture → Analyze → Explain</div>',
        unsafe_allow_html=True
    )

    # CAPTURE CARD
    st.markdown('<div class="card">', unsafe_allow_html=True)
    st.write("### 📸 Capture Product Image")

    if st.button("Capture Image"):
        path = capture_image("data/raw")
        if path:
            st.session_state.last_capture = path
            st.success("Image captured successfully")

    st.markdown('</div>', unsafe_allow_html=True)

    # INSPECTION CARD
    if st.session_state.last_capture:
        img_path = st.session_state.last_capture

        st.markdown('<div class="card">', unsafe_allow_html=True)
        st.image(img_path, use_container_width=True)

        if st.button("🔍 Inspect Quality"):
            label, conf, defect_signals = detect_physical_damage(img_path)

            if label == "GOOD":
                st.markdown('<div class="good">✅ GOOD PACKAGE — STRUCTURE INTACT</div>', unsafe_allow_html=True)
            else:
                st.markdown('<div class="bad">❌ DEFECTIVE PACKAGE — PHYSICAL DAMAGE</div>', unsafe_allow_html=True)

            st.write("Confidence")
            st.progress(conf)

            st.info(explain_result(label, conf, defect_signals))

        st.markdown('</div>', unsafe_allow_html=True)

    else:
        st.info("Capture a product image to begin inspection")

    if st.button("🏠 Back to Home"):
        st.session_state.page = "home"
        st.rerun()
