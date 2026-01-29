# 🎮 PROJECT RPL - Kumpulan Game & Utilitas Python

Koleksi program Python interaktif yang menyenangkan dan edukatif untuk pembelajaran Rekayasa Perangkat Lunak (RPL).

[![Python 3.7+](https://img.shields.io/badge/Python-3.7+-blue.svg)](https://www.python.org/downloads/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

---

## 📋 Daftar Isi

## 📋 Daftar Isi

- [📌 Fitur Utama](#-fitur-utama)
- [📂 Struktur Project](#-struktur-project)
- [🚀 Quick Start](#-quick-start)
- [🎮 Panduan Program](#-panduan-program)
- [🧪 Unit Tests](#-unit-tests)
- [📚 Dokumentasi Detail](#-dokumentasi-detail)
- [🛠️ Troubleshooting](#-troubleshooting)
- [📝 Catatan Pengembang](#-catatan-pengembang)

---

## 📌 Fitur Utama

✅ **4 Game/Utilitas Interaktif**
- Game Lempar Dadu (Dice Rolling)
- Game Tebak Angka (Number Guessing)
- Gunting Batu Kertas (Rock Paper Scissors)
- Pembuat Kode QR (QR Code Generator)

✅ **Struktur Profesional**
- Terorganisir dengan `src/` folder
- Package structure dengan `__init__.py`
- Clear separation of concerns

✅ **Production Ready**
- Error handling komprehensif
- Input validation
- User-friendly messages
- Reusable functions

✅ **Dokumentasi Lengkap**
- README dengan instruksi detail
- Inline documentation & docstrings
- Unit tests
- Example outputs

---

## 📂 Struktur Project

```
PROJECT_RPL/
├── src/                          # Source code utama
│   ├── __init__.py              # Package initialization
│   └── games/                   # Game modules
│       ├── __init__.py
│       ├── dice_game.py         # Game lempar dadu
│       ├── guessing_game.py     # Game tebak angka
│       ├── rock_paper_scissors.py # Gunting batu kertas
│       └── qr_generator.py      # Pembuat QR code
├── tests/                        # Unit tests
│   ├── __init__.py
│   ├── test_dice_game.py
│   ├── test_guessing_game.py
│   ├── test_rock_paper_scissors.py
│   └── test_qr_generator.py
├── docs/                         # Dokumentasi & example output
│   ├── INSTALLATION.md          # Panduan instalasi detail
│   ├── USER_GUIDE.md           # Panduan penggunaan user
│   ├── DEVELOPER_GUIDE.md      # Panduan untuk developer
│   └── EXAMPLE_OUTPUTS.md      # Contoh output program
├── README.md                     # File ini (dokumentasi utama)
├── requirements.txt              # Python dependencies
├── setup.cfg                     # Project configuration
├── .gitignore                    # Git ignore rules
└── .venv/                        # Virtual environment (jangan commit)
```

---

## 🚀 Quick Start

### Prasyarat
- **Python 3.7 atau lebih tinggi**
- **pip** (Python package manager)
- Git (opsional)

### Instalasi

**1. Clone atau download project**
```bash
# Jika menggunakan Git
git clone <repository-url>
cd PROJECT_RPL

# Atau ekstrak dari ZIP file
cd PROJECT_RPL
```

**2. Buat Virtual Environment (Disarankan)**
```bash
# Windows
python -m venv .venv
.venv\Scripts\activate

# macOS/Linux
python3 -m venv .venv
source .venv/bin/activate
```

**3. Install Dependencies**
```bash
pip install -r requirements.txt
```

Jika ada error, install secara manual:
```bash
pip install qrcode Pillow
```

### Menjalankan Program

**Cara 1: Menjalankan dari Python langsung**
```bash
# Game Lempar Dadu
python -m src.games.dice_game

# Game Tebak Angka
python -m src.games.guessing_game

# Gunting Batu Kertas
python -m src.games.rock_paper_scissors

# Pembuat Kode QR
python -m src.games.qr_generator
```

**Cara 2: Dari direktori src/**
```bash
cd src
python games/dice_game.py
python games/guessing_game.py
python games/rock_paper_scissors.py
python games/qr_generator.py
```

**Cara 3: Menggunakan Virtual Environment (Windows PowerShell)**
```bash
& '.\.venv\Scripts\activate'
python -m src.games.dice_game
```

---

## 🎮 Panduan Program

### 1️⃣ Game Lempar Dadu (Dice Rolling Game)

**File:** `src/games/dice_game.py`
**Deskripsi:** Game sederhana untuk melempar dadu virtual dengan hasil dua dadu acak (1-6).

**Cara Bermain:**
```
Lempar dadu? (y/n): y
(4, 2)                    # Hasil: dadu 1 = 4, dadu 2 = 2
Lempar dadu? (y/n): y
(6, 1)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

**Fitur:**
- Loop bermain berulang kali
- Validasi input (hanya 'y' atau 'n')
- Random number generation

---

### 2️⃣ Game Tebak Angka (Number Guessing Game)

**File:** `src/games/guessing_game.py`

**Deskripsi:** Tebak angka acak 1-100 dengan petunjuk tinggi/rendah.

**Cara Bermain:**
```
Tebak angka antara 1 dan 100: 50
Terlalu tinggi                  # Angka lebih kecil dari 50
Tebak angka antara 1 dan 100: 25
Terlalu rendah                  # Angka lebih besar dari 25
Tebak angka antara 1 dan 100: 37
Selamat! Tebakanmu benar!      # Berhasil menebak!

Mainkan lagi? (y/n): y
Tebak angka antara 1 dan 100: ...
```

**Fitur:**
- Loop bermain berulang kali
- Petunjuk tinggi/rendah
- Error handling untuk input non-angka
- Pilihan main lagi

**Tips:** Gunakan binary search (bagi 2 setiap kali) untuk tebakan lebih efisien!

---

### 3️⃣ Gunting Batu Kertas (Rock Paper Scissors)

**File:** `src/games/rock_paper_scissors.py`

**Deskripsi:** Permainan klasik melawan komputer dengan visual emoji.

**Cara Bermain:**
```
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: ✂️
Kamu Menang!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): ...
```

**Pilihan:**
- `r` = Batu 🪨
- `p` = Kertas 📄
- `s` = Gunting ✂️

**Aturan Permainan:**
- **Batu mengalahkan Gunting** 🪨 > ✂️
- **Gunting mengalahkan Kertas** ✂️ > 📄
- **Kertas mengalahkan Batu** 📄 > 🪨
- Pilihan sama = **Seri**

---

### 4️⃣ Pembuat Kode QR (QR Code Generator)

**File:** `src/games/qr_generator.py`

**Deskripsi:** Buat kode QR dari teks atau URL. Hasil file PNG dapat discan dengan smartphone.

**Cara Menggunakan:**
```
Masukkan teks atau URL: https://www.github.com
Masukkan nama file (contoh: qrcode.png): github.png
Kode QR berhasil disimpan sebagai github.png

Buat QR code lagi? (y/n): n
Terima kasih!
```

**Fitur:**
- Input teks atau URL
- Custom nama file
- Auto nama default (qrcode.png)
- Validasi data kosong
- Error handling

**Hasil File:**
- Format: PNG
- Bisa discan dengan QR reader apa pun
- File tersimpan di folder yang sama dengan script

---

## 🧪 Unit Tests

Project ini dilengkapi dengan unit tests menggunakan **pytest**.

### Menjalankan Tests

```bash
# Install pytest (jika belum)
pip install pytest pytest-cov

# Jalankan semua tests
pytest tests/

# Jalankan dengan coverage report
pytest tests/ --cov=src --cov-report=html

# Jalankan test file spesifik
pytest tests/test_dice_game.py -v
```

### File Tests

```
tests/
├── test_dice_game.py           # Tests untuk dice game
├── test_guessing_game.py       # Tests untuk guessing game
├── test_rock_paper_scissors.py # Tests untuk RPS game
└── test_qr_generator.py        # Tests untuk QR generator
```

### Contoh Test Output

```
tests/test_dice_game.py .                                    [ 25%]
tests/test_guessing_game.py .                                [ 50%]
tests/test_rock_paper_scissors.py ..                         [ 75%]
tests/test_qr_generator.py .                                 [100%]

============================== 4 passed in 0.25s ==============================
```

---

## 📸 Contoh Output

### 🎲 Game Lempar Dadu
```
PS C:\PROJECT_RPL> python -m src.games.dice_game
Lempar dadu? (y/n): y
(4, 2)
Lempar dadu? (y/n): y
(6, 1)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

### 🔢 Game Tebak Angka
```
PS C:\PROJECT_RPL> python -m src.games.guessing_game
Tebak angka antara 1 dan 100: 50
Terlalu tinggi
Tebak angka antara 1 dan 100: 25
Terlalu rendah
Tebak angka antara 1 dan 100: 37
Selamat! Tebakanmu benar!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

### ✂️ Gunting Batu Kertas
```
PS C:\PROJECT_RPL> python -m src.games.rock_paper_scissors
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: ✂️
Kamu Menang!

Mainkan lagi? (y/n): n
```

### 📱 Pembuat Kode QR
```
PS C:\PROJECT_RPL> python -m src.games.qr_generator
Masukkan teks atau URL: https://www.github.com
Masukkan nama file (contoh: qrcode.png): github.png
Kode QR berhasil disimpan sebagai github.png

Buat QR code lagi? (y/n): n
```

**➡️ [Lihat 15+ contoh output lengkap di sini!](docs/SCREENSHOTS.md)**

---

## 📚 Dokumentasi Detail

Lihat folder `docs/` untuk dokumentasi lebih lengkap:

1. **[INSTALLATION.md](docs/INSTALLATION.md)** - Panduan instalasi step-by-step
2. **[USER_GUIDE.md](docs/USER_GUIDE.md)** - Panduan lengkap penggunaan
3. **[DEVELOPER_GUIDE.md](docs/DEVELOPER_GUIDE.md)** - Panduan untuk developer
4. **[EXAMPLE_OUTPUTS.md](docs/EXAMPLE_OUTPUTS.md)** - Contoh output & screenshots
5. **[SCREENSHOTS.md](docs/SCREENSHOTS.md)** - 📸 Visual output dari semua program

---

## 🛠️ Troubleshooting

### ❌ Error: "ModuleNotFoundError: No module named 'qrcode'"

**Solusi:**
```bash
pip install qrcode Pillow
```

### ❌ Error: "Python is not recognized"

**Solusi:**
```bash
# Gunakan full path ke Python
C:\Users\YourUser\AppData\Local\Programs\Python\Python312\python.exe -m src.games.dice_game

# Atau aktifkan virtual environment terlebih dahulu
.venv\Scripts\activate
python -m src.games.dice_game
```

### ❌ Error: "UnicodeEncodeError" (Terminal Windows)

**Solusi:** Set terminal encoding ke UTF-8
```bash
chcp 65001
```

### ❌ Program tidak merespons input

**Solusi:**
- Klik terminal window untuk fokus
- Pastikan Anda mengetik dan menekan Enter
- Cek apakah ada bacaan yang tertunda di input

### ❌ File QR code tidak tersimpan

**Solusi:**
- Pastikan Anda punya write permission di folder
- Gunakan path absolut untuk nama file
- Contoh: `C:\Users\YourUser\Downloads\qrcode.png`

---

## 📝 Catatan Pengembang

### Teknologi Stack
- **Python 3.7+**
- **qrcode** - Librari QR code generation
- **Pillow** - Image processing
- **pytest** - Unit testing framework

### Prinsip Coding
- ✅ Clean Code - Kode yang mudah dibaca
- ✅ DRY (Don't Repeat Yourself) - Hindari duplikasi
- ✅ Function-based - Modular dan reusable
- ✅ Documentation - Docstrings di setiap fungsi
- ✅ Error Handling - Try-except untuk edge cases

### Cara Menambah Game Baru

1. **Buat file baru** di `src/games/my_new_game.py`
2. **Buat fungsi main** dengan prefix `play_` atau `generate_`
3. **Tambahkan docstring** yang jelas
4. **Update `src/games/__init__.py`**
5. **Buat test file** di `tests/test_my_new_game.py`

Contoh template:
```python
# src/games/my_new_game.py
"""
Deskripsi Game
"""


def play_my_game():
    """Jalankan game saya."""
    while True:
        # Game logic di sini
        pass


if __name__ == "__main__":
    play_my_game()
```

---

## 📄 Lisensi

Project ini dibuat untuk tujuan pembelajaran RPL (Rekayasa Perangkat Lunak).

Silakan modifikasi dan kembangkan sesuai kebutuhan!

---

## 🤝 Kontribusi

Jika ingin berkontribusi:

1. Fork project ini
2. Buat branch baru (`git checkout -b feature/AmazingFeature`)
3. Commit perubahan (`git commit -m 'Add some AmazingFeature'`)
4. Push ke branch (`git push origin feature/AmazingFeature`)
5. Buat Pull Request

---

## 📞 Kontak & Support

- 📧 Email: your-email@example.com
- 💬 Discord: [Link Discord Server]
- 🐛 Issues: [GitHub Issues]

---

**Terima kasih sudah menggunakan PROJECT RPL! Semoga program ini bermanfaat untuk pembelajaran Anda. 🎉**

---

## 🗓️ Changelog

### Version 1.0.0 (18 Jan 2026)
- ✅ Initial release
- ✅ 4 game/utilitas siap pakai
- ✅ Unit tests lengkap
- ✅ Dokumentasi komprehensif
- ✅ Struktur project professional

---

**Last Updated:** January 18, 2026
