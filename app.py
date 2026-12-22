"""Streamlit wrapper for the original, unchanged static letter."""
from pathlib import Path
import base64
import streamlit as st

BASE = Path(__file__).resolve().parent
st.set_page_config(page_title="For Mommy Charlotte ♡", page_icon="🎀", layout="wide", initial_sidebar_state="collapsed")

# Remove the normal app padding and give the original page its own viewport.
st.html("""
<style>
    .stApp {background: #fdf5f6;}
    .block-container, [data-testid="stMainBlockContainer"] {
        padding: 0 !important;
        margin: 0 !important;
        max-width: none !important;
    }
    [data-testid="stHeader"], [data-testid="stToolbar"],
    [data-testid="stDecoration"], footer {display: none !important;}
    iframe {
        display: block !important;
        width: 100% !important;
        height: 100vh !important;
        height: 100dvh !important;
        border: none !important;
    }
</style>
""")

def build_letter() -> str:
    """Inline local assets, because the iframe cannot resolve local file paths."""
    page = (BASE / "index.html").read_text(encoding="utf-8")
    css = (BASE / "style.css").read_text(encoding="utf-8")
    js = (BASE / "script.js").read_text(encoding="utf-8")
    image = (BASE / "assets" / "mommy-marco.webp").read_bytes()
    photo = "data:image/webp;base64," + base64.b64encode(image).decode("ascii")
    page = page.replace('<link rel="stylesheet" href="style.css">', "<style>" + css + "</style>", 1)
    page = page.replace('<script src="script.js" defer></script>', "<script>" + js + "</script>", 1)
    page = page.replace('src="assets/mommy-marco.webp"', 'src="' + photo + '"', 1)
    return page

# All HTML is controlled local project content, not external user-supplied input.
st.iframe(build_letter(), width="stretch", height=800)
