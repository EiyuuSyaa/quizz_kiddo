"""Tab "Papan nilai": podium dan tabel peringkat."""

import streamlit as st

from config import SUBJECTS
from core.storage import get_leaderboard
from ui.components import format_wib, podium_html


def render_leaderboard_tab():
    st.subheader("Papan nilai")

    pick = st.segmented_control(
        "Mata pelajaran", ["Semua"] + SUBJECTS, default="Semua",
        label_visibility="collapsed",
    )
    subject = None if pick in (None, "Semua") else pick
    rows = get_leaderboard(subject)

    if not rows:
        st.info(
            "Belum ada nilai untuk pilihan ini. Selesaikan satu kuis, "
            "lalu hasilnya muncul di sini."
        )
        return

    st.html(podium_html(rows[:3]))

    table = []
    for rank, row in enumerate(rows, start=1):
        table.append({
            "Peringkat": rank,
            "Nama": row["student_name"],
            "Kelas": row["grade"],
            "Mata pelajaran": row["subject"],
            "Nilai": row["score"],
            "Benar": f'{row["correct_answers"]}/{row["total_questions"]}',
            "Waktu selesai": format_wib(row["completed_at"]),
        })

    st.dataframe(
        table,
        hide_index=True,
        width="stretch",
        column_config={
            "Nilai": st.column_config.ProgressColumn(
                "Nilai", min_value=0, max_value=100, format="%d"
            ),
        },
    )
