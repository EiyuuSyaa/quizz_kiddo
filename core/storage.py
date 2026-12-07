"""Penyimpanan hasil kuis di file JSON."""

import json
import os
import threading
from datetime import datetime, timezone

from config import RESULTS_PATH

_LOCK = threading.Lock()


def _load(path=RESULTS_PATH):
    """Baca daftar hasil. File yang belum ada dianggap sebagai daftar kosong."""
    try:
        with path.open(encoding="utf-8") as file:
            return json.load(file)
    except FileNotFoundError:
        return []


def _save(rows, path=RESULTS_PATH):
    """Tulis ke file sementara lalu ganti nama.

    Dengan cara ini file tidak pernah tertinggal dalam keadaan setengah
    tertulis kalau proses berhenti di tengah jalan.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary_path = path.with_suffix(".json.tmp")
    with temporary_path.open("w", encoding="utf-8") as file:
        json.dump(rows, file, ensure_ascii=False, indent=2)
    os.replace(temporary_path, path)


def ensure_store(path=RESULTS_PATH):
    """Buat file hasil kosong kalau belum ada."""
    with _LOCK:
        if not path.exists():
            _save([], path)


def save_result(name, grade, subject, correct, total, score, path=RESULTS_PATH):
    """Tambahkan satu hasil kuis dengan id berurutan."""
    with _LOCK:
        rows = _load(path)
        new_id = max((row["id"] for row in rows), default=0) + 1
        rows.append({
            "id": new_id,
            "student_name": name,
            "grade": grade,
            "subject": subject,
            "correct_answers": correct,
            "total_questions": total,
            "score": score,
            "completed_at": datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M:%S"),
        })
        _save(rows, path)


def get_leaderboard(subject=None, path=RESULTS_PATH):
    """Ambil maksimal 100 hasil, diurutkan dari nilai tertinggi."""
    rows = _load(path)
    if subject:
        rows = [row for row in rows if row["subject"] == subject]
    rows.sort(key=lambda row: (-row["score"], row["id"]))
    return rows[:100]


def get_stats(path=RESULTS_PATH):
    """Kembalikan (jumlah kuis, rata-rata nilai)."""
    rows = _load(path)
    if not rows:
        return 0, 0
    average = sum(row["score"] for row in rows) / len(rows)
    return len(rows), average
