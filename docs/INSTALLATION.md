# 📦 Panduan Instalasi Detail PROJECT RPL

Panduan lengkap untuk menginstal dan setup PROJECT RPL di komputer Anda.

## 📋 Prasyarat

Sebelum memulai, pastikan Anda memiliki:

1. **Python 3.7 atau lebih tinggi**
   - Download dari: https://www.python.org/downloads/
   - Pastikan untuk check "Add Python to PATH" saat install

2. **pip** (sudah termasuk dengan Python)
   - Verifikasi dengan: `python -m pip --version`

3. **Text Editor atau IDE** (opsional tapi disarankan)
   - VS Code: https://code.visualstudio.com/
   - PyCharm Community: https://www.jetbrains.com/pycharm/
   - Sublime Text: https://www.sublimetext.com/

## 🚀 Langkah-Langkah Instalasi

### 1. Download atau Clone Project

**Cara A: Download ZIP**
```bash
# Buka https://github.com/yourusername/PROJECT_RPL
# Klik tombol "Code" → "Download ZIP"
# Ekstrak file ZIP ke lokasi yang diinginkan
# Contoh: C:\Users\YourName\Documents\PROJECT_RPL
```

**Cara B: Menggunakan Git (jika sudah terinstall)**
```bash
git clone https://github.com/yourusername/PROJECT_RPL.git
cd PROJECT_RPL
```

### 2. Buat Virtual Environment

Virtual environment adalah lingkungan Python terisolasi untuk project Anda.

**Windows:**
```bash
# Buka Command Prompt atau PowerShell
# Navigasi ke folder project
cd C:\Users\YourName\Downloads\PROJECT_RPL

# Buat virtual environment
python -m venv .venv

# Aktifkan virtual environment
.venv\Scripts\activate

# Jika menggunakan PowerShell dan error, jalankan:
# Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

**macOS/Linux:**
```bash
# Buka Terminal
cd ~/Downloads/PROJECT_RPL

# Buat virtual environment
python3 -m venv .venv

# Aktifkan virtual environment
source .venv/bin/activate
```

### 3. Install Dependencies

Dengan virtual environment sudah aktif:

```bash
# Upgrade pip (recommended)
pip install --upgrade pip

# Install dari requirements.txt
pip install -r requirements.txt

# Atau install manually
pip install qrcode Pillow pytest pytest-cov
```

### 4. Verifikasi Instalasi

```bash
# Test import qrcode
python -c "import qrcode; print('qrcode OK')"

# Test import Pillow
python -c "from PIL import Image; print('Pillow OK')"

# Cek versi Python
python --version

# Cek installed packages
pip list
```

## ✅ Verifikasi Setup

Jalankan test untuk memastikan semuanya berjalan:

```bash
# Jalankan semua tests
pytest tests/

# Atau dengan verbose
pytest tests/ -v

# Dengan coverage report
pytest tests/ --cov=src --cov-report=term-missing
```

Expected output:
```
tests/test_dice_game.py .                                    [ 25%]
tests/test_guessing_game.py .                                [ 50%]
tests/test_rock_paper_scissors.py ..                         [ 75%]
tests/test_qr_generator.py .                                 [100%]

============================== 4 passed in 0.25s ==============================
```

## 🎮 Test Menjalankan Program

Setelah instalasi, test jalankan salah satu game:

```bash
# Aktifkan virtual environment (jika belum)
.venv\Scripts\activate  # Windows
# atau
source .venv/bin/activate  # macOS/Linux

# Jalankan game dice
python -m src.games.dice_game
```

Input `y` kemudian `n` untuk test:
```
Lempar dadu? (y/n): y
(3, 5)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

## 🐛 Troubleshooting

### Problem 1: "Python is not recognized"

**Penyebab:** Python tidak di-add ke PATH

**Solusi:**
```bash
# Gunakan full path
C:\Users\YourName\AppData\Local\Programs\Python\Python312\python.exe --version

# Atau reinstall Python dengan check "Add Python to PATH"
```

### Problem 2: "No module named venv"

**Penyebab:** venv tidak terinstall

**Solusi:**
```bash
# Windows (gunakan py launcher)
py -m venv .venv

# macOS/Linux
python3 -m venv .venv
```

### Problem 3: "Cannot activate virtual environment"

**Penyebab:** PowerShell execution policy terlalu ketat

**Solusi:**
```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### Problem 4: "ModuleNotFoundError: No module named 'qrcode'"

**Penyebab:** Dependencies belum terinstall

**Solusi:**
```bash
# Pastikan venv aktif
# Kemudian install lagi
pip install qrcode Pillow
```

### Problem 5: "Permission denied" saat jalankan script

**Penyebab:** Script tidak punya permission execute

**Solusi:**
```bash
# Linux/macOS
chmod +x src/games/dice_game.py

# Atau jalankan melalui Python
python src/games/dice_game.py
```

### Problem 6: "UnicodeEncodeError" di terminal Windows

**Penyebab:** Terminal encoding bukan UTF-8

**Solusi:**
```bash
# Set terminal ke UTF-8
chcp 65001

# Kemudian jalankan program lagi
python -m src.games.dice_game
```

## 🔄 Deactivate & Cleanup

Setelah selesai menggunakan:

```bash
# Deactivate virtual environment
deactivate

# Atau hapus virtual environment (opsional)
rm -rf .venv  # Linux/macOS
rmdir /s .venv  # Windows CMD
Remove-Item -Recurse .venv  # Windows PowerShell
```

## 📊 Setup Checklist

Pastikan Anda sudah:

- [ ] Download/clone PROJECT_RPL
- [ ] Buat virtual environment (.venv)
- [ ] Aktifkan virtual environment
- [ ] Install requirements.txt
- [ ] Jalankan pytest untuk verify
- [ ] Tes jalankan salah satu game
- [ ] Baca README.md untuk dokumentasi lengkap

## 📞 Butuh Bantuan?

Jika mengalami masalah:

1. Baca kembali error message dengan teliti
2. Cek [Troubleshooting](#-troubleshooting) section
3. Cek Python version (harus 3.7+)
4. Cek virtual environment sudah aktif
5. Coba run `pip install --upgrade pip setuptools wheel`
6. Hubungi developer melalui Issues di GitHub

---

**Selamat! Instalasi selesai. Sekarang buka README.md untuk mulai menggunakan program! 🎉**
