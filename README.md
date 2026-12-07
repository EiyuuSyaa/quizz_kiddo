# QuizKiddo MVP

Prototipe aplikasi ujian pilihan ganda untuk siswa SD kelas 1–6.

## Fitur

- Input nama dan pilih kelas 1–6
- Pilih 8 mata pelajaran (IPAS mulai kelas 3)
- Soal menyesuaikan kelas dan mata pelajaran
- Ujian pilihan ganda dengan timer 5 menit
- Penilaian otomatis dan pembahasan jawaban
- Papan nilai dengan podium dan tabel peringkat
- Riwayat nilai tersimpan di file JSON (`data/results.json`)

## Menjalankan di Windows

```powershell
cd quiz_kiddo
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
streamlit run app.py
```

## Membagikan proyek sebagai ZIP

Jangan men-zip folder `.venv`. Isinya bisa ratusan MB dan hanya cocok untuk
komputer ini; penerima cukup membuat venv sendiri dari `requirements.txt`.

Cara cepat, dari folder proyek:

```powershell
py scripts/make_share_zip.py
```

Hasilnya `..\quiz_kiddo-share.zip`, yaitu di folder induk supaya ZIP tidak
memasukkan dirinya sendiri. Script ini otomatis membuang:

- `.venv/` dan folder virtual environment lain
- semua `__pycache__/` dan file `*.pyc`
- cache editor (`.idea/`, `.vscode/`, `.pytest_cache/`)
- file rahasia seperti `.streamlit/secrets.toml`, `.env`, `credentials.toml`
- arsip lama `*.zip`, file `*.tmp`, dan `*.log`

`data/results.json` ikut dikosongkan (`[]`) agar data siswa tidak terbawa.
Kalau memang ingin menyertakan data asli, tambahkan `--keep-results`
(tidak disarankan).

Kalau ingin men-zip manual, pilih semua item **kecuali** daftar di atas,
lalu kosongkan `data/results.json` menjadi `[]`.

Setelah ZIP diterima, penerima menjalankan langkah pada bagian
"Menjalankan di Windows" di bawah.

## Struktur proyek

```text
quiz_kiddo/
├── app.py                  # entry point: page config, CSS, tab
├── config.py               # path, daftar kelas, SUBJECT_META, durasi ujian
├── core/
│   ├── __init__.py
│   ├── questions.py        # muat + validasi bank soal
│   ├── scoring.py          # hitung benar/salah, nilai, pembahasan
│   └── storage.py          # baca/tulis results.json, leaderboard, statistik
├── ui/
│   ├── __init__.py
│   ├── about_page.py       # tab "Tentang"
│   ├── components.py       # hero, kartu hasil, podium, chips, format WIB
│   ├── exam_page.py        # tab "Mulai kuis": form, soal, timer, hasil
│   ├── leaderboard_page.py # tab "Papan nilai"
│   └── styles.py           # memasang CSS dari assets/styles.css
├── data/
│   ├── questions.json      # bank soal
│   └── results.json        # hasil kuis, ditulis otomatis
├── assets/
│   └── styles.css          # seluruh CSS tampilan
├── docs/
│   └── Kumpulan Soal SD Kelas 1–6.md
├── scripts/
│   └── make_share_zip.py   # pembuat ZIP bersih untuk dibagikan
├── .streamlit/config.toml
├── .gitignore
├── requirements.txt
└── README.md
```

Pembagian tanggung jawab:

- `core/` tidak bergantung pada Streamlit.
- `ui/` hanya menangani tampilan dan interaksi Streamlit.
- `config.py` menjadi satu tempat untuk konstanta yang dipakai bersama.
- `assets/styles.css` memisahkan desain dari kode Python.

## Format `data/questions.json`

```json
{
  "questions": [
    {
      "grade": 1,
      "subject": "Matematika",
      "question": "5 + 3 = ...",
      "options": ["6", "8", "9"],
      "answer": 1
    }
  ]
}
```

- `grade`: 1–6.
- `subject`: harus salah satu dari `Agama`, `Pancasila`, `B. Indonesia`,
  `Matematika`, `PJOK`, `Seni Budaya`, `B. Inggris`, `IPAS`.
- `options`: minimal 2 pilihan.
- `answer`: indeks pilihan yang benar (dimulai dari 0).

## Konsep Python yang tetap dipakai

Refactor ini tidak menghilangkan materi dasar Python:

- **Tipe data & variabel** — `config.py`, `core/scoring.py`.
- **String, bilangan & operator** — format nilai, `divmod`, `round`,
  perhitungan rata-rata di `core/storage.py`.
- **Seleksi kondisi** — `if/elif/else` di `ui/components.py`,
  `ui/exam_page.py`, dan validasi `core/questions.py`.
- **Perulangan** — `for` di `core/scoring.py`,
  `ui/leaderboard_page.py`, dan `ui/exam_page.py`.
- **List & tuple** — `SUBJECTS` (list), `GRADES` (tuple), daftar soal,
  dan daftar jawaban.
- **Fungsi** — setiap modul berisi fungsi bernama jelas dan docstring.
- **Modul & eksepsi** — paket `core/` dan `ui/`, `try/except
  FileNotFoundError`, serta `raise ValueError` saat data soal tidak valid.

## Catatan penting

- Nama mata pelajaran memakai bentuk pendek agar muat di UI:
  `Pendidikan Agama dan Budi Pekerti` → `Agama`,
  `Pendidikan Pancasila` → `Pancasila`,
  `Seni dan Budaya` → `Seni Budaya`.
- Penyimpanan JSON cukup untuk pemakaian lokal dan demo. Penulisan dilindungi
  lock dan dilakukan secara atomik, tetapi tidak dirancang untuk banyak penulis
  paralel dalam skala besar.
- Di Streamlit Community Cloud, penyimpanan file lokal tidak dijamin persisten:
  `data/results.json` bisa kembali kosong setiap restart atau redeploy. Untuk
  data siswa sungguhan, gunakan penyimpanan cloud seperti Google Sheets atau
  Supabase.
- Sebelum dipakai sungguhan, tambahkan pengelolaan soal/admin, pengujian yang
  lebih lengkap, dan penyimpanan cloud yang persisten.
