"""Entry point utama QuizKiddo.

Jalankan dengan:
    streamlit run app.py
"""

import streamlit as st

from core.storage import ensure_store
from ui.about_page import render_about_tab
from ui.components import hero_html
from ui.exam_page import render_exam_tab
from ui.leaderboard_page import render_leaderboard_tab
from ui.styles import inject_styles


def main():
    st.set_page_config(
        page_title="QuizKiddo | Belajar Jadi Seru",
        layout="wide",
    )

    ensure_store()
    inject_styles()
    st.html(hero_html())

    tab_exam, tab_history, tab_about = st.tabs(
        ["Mulai kuis", "Papan nilai", "Tentang"]
    )

    with tab_exam:
        render_exam_tab()

    with tab_history:
        render_leaderboard_tab()

    with tab_about:
        render_about_tab()


if __name__ == "__main__":
    main()
