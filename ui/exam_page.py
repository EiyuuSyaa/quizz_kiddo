"""Tab "Mulai kuis": form, soal, timer, dan hasil."""

import time

import streamlit as st

from config import EXAM_SECONDS, GRADES, SUBJECTS, SUBJECT_META
from core.questions import get_questions
from core.scoring import calculate_result
from core.storage import save_result
from ui.components import aside_html, escape, result_html


def reset_exam_state():
    """Bersihkan state ujian supaya siswa kembali ke halaman awal."""
    keys = [
        "exam_active", "exam_submitted", "exam_questions",
        "exam_started_at", "exam_name", "exam_grade", "exam_subject",
        "exam_result", "time_expired",
    ]
    for key in keys:
        st.session_state.pop(key, None)

    for key in list(st.session_state.keys()):
        if key.startswith("answer_"):
            st.session_state.pop(key, None)


def finish_exam():
    """Hitung hasil, simpan ke file, lalu tandai ujian selesai."""
    questions = st.session_state.exam_questions
    answers = [
        st.session_state.get(f"answer_{index}")
        for index in range(len(questions))
    ]
    elapsed_seconds = time.time() - st.session_state.exam_started_at

    result = calculate_result(questions, answers, elapsed_seconds)
    result["name"] = st.session_state.exam_name
    result["grade"] = st.session_state.exam_grade
    result["subject"] = st.session_state.exam_subject

    save_result(
        result["name"],
        result["grade"],
        result["subject"],
        result["correct"],
        result["total"],
        result["score"],
    )

    st.session_state.exam_result = result
    st.session_state.exam_active = False
    st.session_state.exam_submitted = True


@st.fragment(run_every="1s")
def exam_timer():
    """Timer kecil yang diperbarui tiap detik tanpa rerun seluruh halaman."""
    remaining = max(
        0,
        EXAM_SECONDS - int(time.time() - st.session_state.exam_started_at),
    )
    minutes, seconds = divmod(remaining, 60)
    css_class = "timer low" if remaining <= 60 else "timer"
    st.html(
        f'<div class="{css_class}"><span>Sisa waktu</span>'
        f"<strong>{minutes:02d}:{seconds:02d}</strong></div>"
    )

    if remaining <= 0 and st.session_state.get("exam_active"):
        st.session_state.time_expired = True
        finish_exam()
        st.rerun()


def render_result():
    result = st.session_state.exam_result
    st.subheader(f"Hasil kuis {result['name']}")

    if st.session_state.get("time_expired"):
        st.warning("Waktu habis, jadi jawabanmu dikumpulkan otomatis.")

    st.html(result_html(result))

    with st.expander("Lihat pembahasan", icon=":material/fact_check:"):
        for index, item in enumerate(result["review"], start=1):
            mark = ":green[:material/check_circle:]" if item["ok"] \
                else ":red[:material/cancel:]"
            st.markdown(f"{mark} **{index}. {item['q']}**")

            if item["ok"]:
                st.caption(f"Jawabanmu benar: {item['right']}")
            else:
                st.caption(
                    f"Jawabanmu: {item['picked'] or 'tidak dijawab'}. "
                    f"Jawaban yang benar: {item['right']}"
                )

    if st.button("Kembali ke halaman awal", icon=":material/home:",
                 width="stretch"):
        reset_exam_state()
        st.rerun()


def render_quiz():
    questions = st.session_state.exam_questions
    total = len(questions)

    st.subheader(f"Kuis {st.session_state.exam_subject}")
    st.caption(
        f"{st.session_state.exam_name}, Kelas {st.session_state.exam_grade}. "
        "Jawab semua soal sebelum waktunya habis. "
        "Setelah dikumpulkan, jawaban tidak bisa diubah lagi."
    )

    with st.container(key="quizbar"):
        exam_timer()
        answered = sum(
            st.session_state.get(f"answer_{index}") is not None
            for index in range(total)
        )
        st.progress(
            answered / total if total else 0,
            text=f"{answered} dari {total} soal terjawab",
        )

    for index, question in enumerate(questions):
        with st.container(key=f"q_{index}"):
            st.html(
                f'<div class="qhead"><span class="qnum">{index + 1}</span>'
                f'<span class="qtext">{escape(question["question"])}</span></div>'
            )
            st.radio(
                "Pilih jawaban:",
                question["options"],
                key=f"answer_{index}",
                index=None,
                label_visibility="collapsed",
            )

    if st.button(
        "Kumpulkan jawaban",
        type="primary",
        icon=":material/send:",
        width="stretch",
    ):
        finish_exam()
        st.rerun()


def render_start_form():
    left, right = st.columns([3, 2], gap="large")

    with left:
        with st.container(key="form_card"):
            st.subheader("Ayo mulai latihan!")
            st.write(
                "Isi namamu, pilih kelas, lalu pilih pelajaran yang mau dikerjakan."
            )
            with st.form("start_form"):
                name = st.text_input(
                    "Nama siswa", max_chars=30,
                    placeholder="Tulis namamu, contoh: Budi",
                )
                grade = st.pills(
                    "Kelas", list(GRADES), default=1,
                    format_func=lambda value: f"Kelas {value}",
                )
                subject = st.pills(
                    "Mata pelajaran", SUBJECTS, default=SUBJECTS[0],
                    format_func=lambda value: f":material/{SUBJECT_META[value][0]}: {value}",
                )
                st.caption("IPAS baru tersedia mulai kelas 3.")
                start = st.form_submit_button(
                    "Mulai kuis", type="primary",
                    icon=":material/play_arrow:", width="stretch",
                )

    with right:
        st.html(aside_html())

    if not start:
        return

    if not name.strip():
        st.error("Nama siswa wajib diisi.")
    elif grade is None or subject is None:
        st.error("Pilih kelas dan mata pelajaran dulu.")
    else:
        questions = get_questions(grade, subject)
        if not questions:
            st.error(f"Belum ada soal {subject} untuk kelas {grade}.")
            return

        for index in range(len(questions)):
            st.session_state.pop(f"answer_{index}", None)

        st.session_state.exam_name = name.strip()
        st.session_state.exam_grade = grade
        st.session_state.exam_subject = subject
        st.session_state.exam_questions = questions
        st.session_state.exam_started_at = time.time()
        st.session_state.exam_active = True
        st.session_state.exam_submitted = False
        st.session_state.time_expired = False
        st.rerun()


def render_exam_tab():
    """Pilih tampilan berdasarkan tahap ujian saat ini."""
    if st.session_state.get("exam_submitted"):
        render_result()
    elif st.session_state.get("exam_active"):
        render_quiz()
    else:
        render_start_form()
