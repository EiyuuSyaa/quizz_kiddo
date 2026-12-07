"""Menyisipkan CSS dari file assets/styles.css."""

import streamlit as st

from config import ASSETS_DIR

STYLES_PATH = ASSETS_DIR / "styles.css"


def inject_styles():
    """Baca CSS dari file terpisah, lalu pasang ke halaman."""
    try:
        css = STYLES_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        st.error(f"File CSS tidak ditemukan: {STYLES_PATH}")
        return

    st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
