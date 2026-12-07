"""Potongan HTML untuk tampilan QuizKiddo."""

import html
from datetime import datetime, timedelta

from config import SUBJECT_META
from core.storage import get_stats


def escape(value):
    """Amankan teks sebelum dimasukkan ke HTML."""
    return html.escape(str(value))


def format_wib(timestamp):
    """Timestamp disimpan dalam UTC; tampilkan dalam WIB."""
    try:
        date_time = datetime.strptime(timestamp, "%Y-%m-%d %H:%M:%S")
        date_time = date_time + timedelta(hours=7)
        return date_time.strftime("%d/%m/%Y %H:%M")
    except (TypeError, ValueError):
        return timestamp


def hero_html():
    return """
<div class="hero">
  <h1>QuizKiddo</h1>
  <div class="marker" aria-hidden="true"></div>
  <p>Kuis seru buat anak SD kelas 1 sampai 6. Pilih pelajaran,
  kerjakan soalnya, lalu lihat nilaimu.</p>
</div>
"""


def aside_html():
    count, average = get_stats()
    return f"""
<div class="bento two">
  <div class="tile"><small>Kuis dikerjakan</small><b>{count}</b></div>
  <div class="tile"><small>Rata-rata nilai</small><b>{average:.0f}</b></div>
  <div class="tile"><small>Soal per kuis</small><b>3</b></div>
  <div class="tile"><small>Waktu mengerjakan</small><b>5 menit</b></div>
  <div class="tile full howto"><small>Cara mainnya</small>
    <ol>
      <li>Tulis namamu dan pilih kelas.</li>
      <li>Pilih pelajaran, lalu jawab semua soal.</li>
      <li>Kumpulkan dan lihat nilaimu.</li>
    </ol>
  </div>
</div>"""


def result_html(result):
    color = SUBJECT_META.get(result["subject"], (None, "#1F6FEB"))[1]
    score = result["score"]

    if score >= 85:
        stars = 3
        message = f"Nilaimu {score:.0f}. Hebat sekali, pertahankan ya!"
    elif score >= 70:
        stars = 2
        message = f"Nilaimu {score:.0f}. Bagus, terus berlatih biar makin jago."
    else:
        stars = 1
        message = (f"Nilaimu {score:.0f}. Jangan menyerah, "
                   "pelajari lagi materinya lalu coba lagi.")

    minutes, seconds = divmod(result["seconds"], 60)
    return f"""
<div class="bento">
  <div class="tile score" style="background:{color}">
    <div class="stars" role="img" aria-label="{stars} dari 3 bintang">{"★" * stars}{"☆" * (3 - stars)}</div>
    <div class="big">{score:.0f}</div>
    <div>nilai dari 100</div>
  </div>
  <div class="tile"><small>Jawaban benar</small><b>{result['correct']}/{result['total']}</b></div>
  <div class="tile"><small>Waktu</small><b>{minutes}:{seconds:02d}</b></div>
  <div class="tile"><small>Kelas</small><b>{escape(result['grade'])}</b></div>
  <div class="tile"><small>Pelajaran</small><b class="sm">{escape(result['subject'])}</b></div>
  <div class="tile full msg">{escape(message)}</div>
</div>"""


def podium_html(top):
    parts = []
    for position in (1, 0, 2):  # juara 2, 1, 3 supaya juara 1 di tengah
        if position >= len(top):
            continue
        row = top[position]
        parts.append(
            f'<div class="pod p{position + 1}">'
            f'<div class="pn">{escape(row["student_name"])}</div>'
            f'<div class="ps"><b>{row["score"]:.0f}</b> '
            f'{escape(row["subject"])}, Kelas {escape(row["grade"])}</div>'
            f'<div class="pb">{position + 1}</div></div>'
        )
    return f'<div class="podium">{"".join(parts)}</div>'


def chips_html():
    chips = "".join(
        f'<span class="chip"><i style="background:{color}"></i>{escape(name)}</span>'
        for name, (_, color) in SUBJECT_META.items()
    )
    return f'<div class="chips">{chips}</div>'
