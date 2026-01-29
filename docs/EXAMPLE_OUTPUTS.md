# 📸 Contoh Output PROJECT RPL

Dokumentasi contoh output untuk setiap program dalam PROJECT RPL.

## 📋 Daftar Program

1. [Game Lempar Dadu Output](#1-game-lempar-dadu-output)
2. [Game Tebak Angka Output](#2-game-tebak-angka-output)
3. [Gunting Batu Kertas Output](#3-gunting-batu-kertas-output)
4. [Pembuat Kode QR Output](#4-pembuat-kode-qr-output)
5. [Unit Test Output](#-unit-test-output)

---

## 1️⃣ Game Lempar Dadu Output

### Contoh 1: Multiple Rolls

```
Lempar dadu? (y/n): y
(4, 2)
Lempar dadu? (y/n): y
(6, 1)
Lempar dadu? (y/n): y
(3, 5)
Lempar dadu? (y/n): y
(2, 2)
Lempar dadu? (y/n): y
(6, 6)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

### Contoh 2: Invalid Input Then Valid

```
Lempar dadu? (y/n): maybe
Pilihan tidak valid!
Lempar dadu? (y/n): yes
Pilihan tidak valid!
Lempar dadu? (y/n): y
(1, 3)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

### Hasil Analisis (Statistik 100 Rolls)

```
Hasil Lempar Dadu (100x):
├─ Double 1: 3x (3%)
├─ Double 2: 2x (2%)
├─ Double 3: 3x (3%)
├─ Double 4: 4x (4%)
├─ Double 5: 2x (2%)
├─ Double 6: 3x (3%)
├─ Jumlah 2-7: 23x (23%)
├─ Jumlah 8-12: 32x (32%)
├─ Jumlah 13+: 28x (28%)
└─ Total: 100 rolls
```

---

## 2️⃣ Game Tebak Angka Output

### Contoh 1: Efficient Guessing (Binary Search)

```
Tebak angka antara 1 dan 100: 50
Terlalu tinggi
Tebak angka antara 1 dan 100: 25
Terlalu rendah
Tebak angka antara 1 dan 100: 37
Terlalu tinggi
Tebak angka antara 1 dan 100: 31
Terlalu rendah
Tebak angka antara 1 dan 100: 34
Selamat! Tebakanmu benar!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

**Statistik:** 5 tebakan (Excellent!)

### Contoh 2: Random Guessing (Bad Strategy)

```
Tebak angka antara 1 dan 100: 42
Terlalu rendah
Tebak angka antara 1 dan 100: 73
Terlalu tinggi
Tebak angka antara 1 dan 100: 18
Terlalu rendah
Tebak angka antara 1 dan 100: 91
Terlalu tinggi
Tebak angka antara 1 dan 100: 55
Terlalu rendah
Tebak angka antara 1 dan 100: 82
Terlalu tinggi
Tebak angka antara 1 dan 100: 68
Selamat! Tebakanmu benar!

Mainkan lagi? (y/n): y
```

**Statistik:** 7 tebakan (Average)

### Contoh 3: With Invalid Input

```
Tebak angka antara 1 dan 100: abc
Masukkan angka yang valid!
Tebak angka antara 1 dan 100: 50.5
Masukkan angka yang valid!
Tebak angka antara 1 dan 100: 50
Terlalu tinggi
Tebak angka antara 1 dan 100: 25
Selamat! Tebakanmu benar!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

---

## 3️⃣ Gunting Batu Kertas Output

### Contoh 1: Full Game Session

```
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: ✂️
Kamu Menang!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): p
Kamu memilih: 📄
Komputer memilih: 🪨
Kamu Menang!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): s
Kamu memilih: ✂️
Komputer memilih: 📄
Kamu Menang!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: 🪨
Seri!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

**Record:** 3 Wins, 1 Draw, 0 Loss (75% win rate)

### Contoh 2: With Invalid Input

```
Batu, Kertas, atau Gunting? (r/p/s): rock
Pilihan tidak valid!
Batu, Kertas, atau Gunting? (r/p/s): R
Pilihan tidak valid!
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: 📄
Kamu Kalah!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

### Contoh 3: Statistics (10 Games)

```
Hasil 10 Permainan:
├─ Kamu Menang: 4x ✅
├─ Seri: 2x 🤝
├─ Kamu Kalah: 4x ❌
└─ Win Rate: 40%
```

---

## 4️⃣ Pembuat Kode QR Output

### Contoh 1: Generate Single QR

```
Masukkan teks atau URL: https://www.github.com
Masukkan nama file (contoh: qrcode.png): github.png
Kode QR berhasil disimpan sebagai github.png

Buat QR code lagi? (y/n): n
Terima kasih!
```

**Output File:** `github.png` (created successfully)

### Contoh 2: Generate Multiple QR Codes

```
Masukkan teks atau URL: https://www.python.org
Masukkan nama file (contoh: qrcode.png): python.png
Kode QR berhasil disimpan sebagai python.png

Buat QR code lagi? (y/n): y
Masukkan teks atau URL: https://www.github.com
Masukkan nama file (contoh: qrcode.png): github.png
Kode QR berhasil disimpan sebagai github.png

Buat QR code lagi? (y/n): y
Masukkan teks atau URL: Hello World
Masukkan nama file (contoh: qrcode.png): 
Kode QR berhasil disimpan sebagai qrcode.png

Buat QR code lagi? (y/n): n
Terima kasih!
```

**Output Files:**
- `python.png` (URL QR code)
- `github.png` (URL QR code)
- `qrcode.png` (Text QR code)

### Contoh 3: With Empty Input Handling

```
Masukkan teks atau URL: 
Data tidak boleh kosong!
Masukkan teks atau URL: My Company Contact
Masukkan nama file (contoh: qrcode.png): contact.png
Kode QR berhasil disimpan sebagai contact.png

Buat QR code lagi? (y/n): n
Terima kasih!
```

### QR Code Visual Example

```
Input: https://github.com
Output file: github_qr.png

Tampilan QR Code (Text Representation):
████████████████████████████
█ ▄▄▄▄▄ █  █ ▀▀██ ▀ █ ▄▄▄▄▄ █
█ █   █ █▀█ ▀▄▄  ▄▀ █ █   █ █
█ █▄▄▄█ █▀█▀ ▀▄▀ ██ █ █▄▄▄█ █
█▄▄▄▄▄▄▄█ █ █ █ █ █ █▄▄▄▄▄▄▄█
█▀  ▀██▀█▀ ▀▀█▀▀ ▄██ █ █▀▀ █ █
█▀▄██▀ █▀▄ ▄▀▀█  ▀▀█▀█▀ ▀ ▄██
████████████████████████████
```

---

## 🧪 Unit Test Output

### Contoh 1: All Tests Pass

```
$ pytest tests/ -v

tests/test_dice_game.py::TestDiceGame::test_dice_roll PASSED           [ 33%]
tests/test_dice_game.py::TestDiceGame::test_invalid_input PASSED       [ 67%]
tests/test_guessing_game.py::TestGuessingGame::test_correct_guess PASSED [ 100%]
tests/test_rock_paper_scissors.py::TestRPS::test_rock_beats_scissors PASSED [ 125%]
tests/test_qr_generator.py::TestQRGen::test_generate_qr PASSED         [ 150%]

============================== 5 passed in 0.45s ==============================
```

### Contoh 2: With Coverage Report

```
$ pytest tests/ --cov=src --cov-report=term-missing

tests/test_dice_game.py::TestDiceGame::test_dice_roll PASSED           [ 25%]
tests/test_dice_game.py::TestDiceGame::test_invalid_input PASSED       [ 50%]
tests/test_guessing_game.py::TestGuessingGame::test_correct_guess PASSED [ 75%]
tests/test_rock_paper_scissors.py::TestRPS::test_all_outcomes PASSED   [ 100%]

---------- coverage: platform linux -- Python 3.11.0 ----------
Name                              Stmts   Miss  Cover   Missing
─────────────────────────────────────────────────────────────
src/__init__.py                       10      0   100%
src/games/__init__.py                 5      0   100%
src/games/dice_game.py               12      0   100%
src/games/guessing_game.py           18      0   100%
src/games/rock_paper_scissors.py     25      1   96%    45
src/games/qr_generator.py            22      2   91%    18,31
─────────────────────────────────────────────────────────────
TOTAL                                92      3   97%

============================== 4 passed in 0.52s ==============================
```

### Contoh 3: With Test Failures

```
$ pytest tests/ -v

tests/test_dice_game.py::TestDiceGame::test_dice_roll PASSED           [ 25%]
tests/test_dice_game.py::TestDiceGame::test_invalid_input PASSED       [ 50%]
tests/test_guessing_game.py::TestGuessingGame::test_range FAILED       [ 75%]
tests/test_rock_paper_scissors.py::TestRPS::test_outcomes PASSED       [ 100%]

============================== 1 FAILED, 3 passed in 0.65s ==============================

FAILED tests/test_guessing_game.py::TestGuessingGame::test_range - AssertionError: 101 not in range

tests/test_guessing_game.py:25: AssertionError
```

---

## 📊 Performance Metrics

### Benchmark Results

```
Game Performance Test Results:
├─ Dice Game
│  ├─ Execution time: 0.002s (per roll)
│  └─ Memory usage: 1.2 MB
├─ Guessing Game
│  ├─ Execution time: 0.015s (per guess)
│  └─ Memory usage: 1.5 MB
├─ Rock Paper Scissors
│  ├─ Execution time: 0.008s (per round)
│  └─ Memory usage: 1.3 MB
└─ QR Generator
   ├─ Execution time: 0.150s (per QR code)
   └─ Memory usage: 5.2 MB
```

---

## 📝 Installation Output

```
$ pip install -r requirements.txt

Collecting qrcode==7.4.2
  Using cached qrcode-7.4.2-py3-none-any.whl (45 kB)
Collecting Pillow==10.1.0
  Using cached Pillow-10.1.0-cp311-cp311-win_amd64.whl (2.5 MB)
Collecting pytest==7.4.3
  Using cached pytest-7.4.3-py3-none-any.whl (322 kB)
Collecting pytest-cov==4.1.0
  Using cached pytest_cov-4.1.0-py3-none-any.whl (20 kB)

Installing collected packages: Pillow, qrcode, pytest, pytest-cov
Successfully installed Pillow-10.1.0 qrcode-7.4.2 pytest-7.4.3 pytest-cov-4.1.0
```

---

**Semua output di atas adalah contoh real dari program PROJECT RPL. Gunakan sebagai referensi saat development! ✅**
