"""Logika penilaian kuis, terpisah dari tampilan Streamlit."""

from config import EXAM_SECONDS


def calculate_result(questions, answers, elapsed_seconds,
                     exam_seconds=EXAM_SECONDS):
    """Hitung jawaban benar, nilai, waktu, dan pembahasan.

    `answers` adalah list berisi jawaban yang dipilih siswa. Nilai None
    berarti soal tidak dijawab.
    """
    correct = 0
    review = []

    for index, question in enumerate(questions):
        selected = answers[index] if index < len(answers) else None
        right = question["options"][question["answer"]]
        is_correct = selected == right

        if is_correct:
            correct += 1

        review.append({
            "q": question["question"],
            "picked": selected,
            "right": right,
            "ok": is_correct,
        })

    total = len(questions)
    score = round((correct / total) * 100, 2) if total else 0
    seconds = min(exam_seconds, max(0, int(elapsed_seconds)))

    return {
        "correct": correct,
        "total": total,
        "score": score,
        "seconds": seconds,
        "review": review,
    }
