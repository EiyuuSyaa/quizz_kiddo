"""Konstanta dan pengaturan global QuizKiddo."""

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
ASSETS_DIR = BASE_DIR / "assets"
QUESTIONS_PATH = DATA_DIR / "questions.json"
RESULTS_PATH = DATA_DIR / "results.json"

EXAM_SECONDS = 5 * 60  

GRADES = (1, 2, 3, 4, 5, 6)

SUBJECT_META = {
    "Agama": ("favorite", "#7B5CC9"),
    "Pancasila": ("flag", "#C42F3D"),
    "B. Indonesia": ("menu_book", "#A6325F"),
    "Matematika": ("calculate", "#1F6FEB"),
    "PJOK": ("sports_soccer", "#2E9E6B"),
    "Seni Budaya": ("palette", "#B85F0B"),
    "B. Inggris": ("translate", "#0E8FA6"),
    "IPAS": ("science", "#6B8E23"),
}
SUBJECTS = list(SUBJECT_META)
