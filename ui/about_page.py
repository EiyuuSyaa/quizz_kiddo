"""Tab "Tentang": penjelasan singkat dan daftar mata pelajaran."""

import streamlit as st

from ui.components import chips_html


def render_about_tab():
    st.subheader("Tentang QuizKiddo")
    st.write(
        "QuizKiddo adalah aplikasi kuis untuk siswa SD kelas 1 sampai 6. "
        "Pilih mata pelajaran, kerjakan soal pilihan ganda dengan batas "
        "waktu, lalu lihat nilaimu."
    )

    st.markdown("**Mata pelajaran yang tersedia:**")
    st.html(chips_html())

