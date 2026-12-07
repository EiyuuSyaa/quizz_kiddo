"""Memuat dan memvalidasi bank soal dari file JSON."""

import json
from functools import lru_cache

from config import GRADES, QUESTIONS_PATH, SUBJECT_META


def validate_questions(questions):
    """Gagal cepat dengan pesan jelas kalau isi questions.json salah."""
    if not isinstance(questions, list):
        raise ValueError("Bagian 'questions' harus berupa list.")

    for question in questions:
        subject = question.get("subject")
        grade = question.get("grade")
        where = f"kelas {grade} {subject}"

        if not question.get("question"):
            raise ValueError(f"Teks soal kosong ({where}).")
        if subject not in SUBJECT_META:
            raise ValueError(f"Mata pelajaran tidak dikenal: {subject}")
        if grade not in GRADES:
            raise ValueError(f"Kelas tidak valid: {grade}")

        options = question.get("options") or []
        if not isinstance(options, list) or len(options) < 2:
            raise ValueError(
                f"Opsi kurang dari 2 ({where}): {question.get('question')}"
            )

        answer = question.get("answer", -1)
        if not isinstance(answer, int) or not 0 <= answer < len(options):
            raise ValueError(
                f"Indeks jawaban salah ({where}): {question.get('question')}"
            )


@lru_cache(maxsize=8)
def _read_questions(path, modified_time):
    """Cache dibedakan berdasarkan path dan waktu ubah file.

    Streamlit hanya memantau file .py, bukan file data seperti .json.
    Dengan mtime sebagai kunci cache, soal baru langsung terbaca setelah
    file disimpan tanpa perlu restart server.
    """
    with path.open(encoding="utf-8") as file:
        data = json.load(file)

    questions = data["questions"]
    validate_questions(questions)
    return questions


def load_questions(path=QUESTIONS_PATH):
    """Muat seluruh soal dari disk (hasil pembacaan di-cache)."""
    modified_time = path.stat().st_mtime
    return _read_questions(path, modified_time)


def get_questions(grade, subject, path=QUESTIONS_PATH):
    """Saring soal sesuai kelas dan mata pelajaran."""
    questions = load_questions(path)
    return [
        question
        for question in questions
        if question["grade"] == grade and question["subject"] == subject
    ]
