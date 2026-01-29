# 👥 Panduan Penggunaan USER GUIDE PROJECT RPL

Panduan lengkap cara menggunakan setiap program dalam PROJECT RPL.

## 📋 Daftar Isi

1. [Setup Awal](#-setup-awal)
2. [Game Lempar Dadu](#1-game-lempar-dadu)
3. [Game Tebak Angka](#2-game-tebak-angka)
4. [Gunting Batu Kertas](#3-gunting-batu-kertas)
5. [Pembuat Kode QR](#4-pembuat-kode-qr)
6. [Tips & Trik](#-tips--trik)

---

## 🔧 Setup Awal

Sebelum menjalankan program, ikuti ini:

### 1. Buka Terminal/Command Prompt

**Windows:**
- Tekan `Win + R`
- Ketik `cmd` atau `powershell`
- Tekan Enter

**macOS/Linux:**
- Buka Terminal application

### 2. Navigasi ke Folder Project

```bash
# Windows
cd C:\Users\YourName\Downloads\PROJECT_RPL

# macOS
cd ~/Downloads/PROJECT_RPL

# Linux
cd ~/Downloads/PROJECT_RPL
```

### 3. Aktifkan Virtual Environment

```bash
# Windows
.venv\Scripts\activate

# macOS/Linux
source .venv/bin/activate
```

Anda akan melihat prefix `(.venv)` di terminal:
```
(.venv) C:\Users\YourName\Downloads\PROJECT_RPL>
```

Sekarang Anda siap menjalankan program!

---

## 1️⃣ Game Lempar Dadu

**Cara Jalankan:**
```bash
python -m src.games.dice_game
```

**Tujuan:** Melempar dadu virtual dan melihat hasil acak.

**Gameplay:**

```
Lempar dadu? (y/n): y
(4, 2)
Lempar dadu? (y/n): y
(6, 1)
Lempar dadu? (y/n): y
(1, 1)
Lempar dadu? (y/n): n
Terima kasih sudah bermain!
```

**Penjelasan:**
- Setiap lemparan menghasilkan 2 angka acak (1-6)
- Format: `(dadu1, dadu2)`
- Tekan `y` untuk lempar lagi
- Tekan `n` untuk keluar

**Tips:**
- Gunakan untuk game probabilitas
- Catat hasil untuk analisis statistik
- Bisa digunakan untuk pembelajaran random number generation

---

## 2️⃣ Game Tebak Angka

**Cara Jalankan:**
```bash
python -m src.games.guessing_game
```

**Tujuan:** Menebak angka acak 1-100 dengan efisien.

**Gameplay:**

```
Tebak angka antara 1 dan 100: 50
Terlalu tinggi
Tebak angka antara 1 dan 100: 25
Terlalu rendah
Tebak angka antara 1 dan 100: 37
Terlalu rendah
Tebak angka antara 1 dan 100: 43
Terlalu tinggi
Tebak angka antara 1 dan 100: 40
Selamat! Tebakanmu benar!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

**Penjelasan:**
- Computer memilih angka acak 1-100
- Anda menebak dan computer memberikan petunjuk
- "Terlalu tinggi" = angka lebih kecil dari tebakan Anda
- "Terlalu rendah" = angka lebih besar dari tebakan Anda
- "Selamat!" = Anda berhasil menebak!

**Tips untuk Menebak Efisien:**

Gunakan **Binary Search** (bagi dua setiap kali):

```
Range awal: 1-100
├─ Tebak 50
│  ├─ Jika tinggi → Range: 1-49
│  │  ├─ Tebak 25
│  │  ├─ ...
│  └─ Jika rendah → Range: 51-100
│     ├─ Tebak 75
│     └─ ...
└─ Ulangi sampai ketemu
```

Contoh game dengan strategi baik:
```
Tebak angka antara 1 dan 100: 50     # Bagi dua
Terlalu rendah
Tebak angka antara 1 dan 100: 75     # Bagi dua bagian atas
Terlalu tinggi
Tebak angka antara 1 dan 100: 62     # Bagi dua tengah
Terlalu rendah
Tebak angka antara 1 dan 100: 68     # Bagi dua tengah atas
Selamat! Tebakanmu benar!
```

**Statistik:**
- Range 1-100 bisa diselesaikan dalam maksimal **7 tebakan** dengan strategi binary search
- Coba catat berapa kali Anda menebak untuk improvement

---

## 3️⃣ Gunting Batu Kertas

**Cara Jalankan:**
```bash
python -m src.games.rock_paper_scissors
```

**Tujuan:** Menang melawan komputer dalam permainan klasik.

**Gameplay:**

```
Batu, Kertas, atau Gunting? (r/p/s): r
Kamu memilih: 🪨
Komputer memilih: ✂️
Kamu Menang!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): p
Kamu memilih: 📄
Komputer memilih: 📄
Seri!

Mainkan lagi? (y/n): y
Batu, Kertas, atau Gunting? (r/p/s): s
Kamu memilih: ✂️
Komputer memilih: 🪨
Kamu Kalah!

Mainkan lagi? (y/n): n
Terima kasih sudah bermain!
```

**Pilihan & Simbol:**
- `r` = Batu 🪨
- `p` = Kertas 📄
- `s` = Gunting ✂️

**Aturan Permainan:**

```
┌─────────────────────────────────┐
│                                 │
│  Batu 🪨  >  Gunting ✂️  >  Kertas 📄  >  Batu 🪨
│                                 │
│  Jika sama → Seri 🤝           │
│                                 │
└─────────────────────────────────┘
```

**Tabel Hasil:**

| Kamu | Komputer | Hasil |
|------|----------|-------|
| 🪨 | ✂️ | ✅ Menang |
| 🪨 | 📄 | ❌ Kalah |
| 🪨 | 🪨 | 🤝 Seri |
| 📄 | 🪨 | ✅ Menang |
| 📄 | ✂️ | ❌ Kalah |
| 📄 | 📄 | 🤝 Seri |
| ✂️ | 📄 | ✅ Menang |
| ✂️ | 🪨 | ❌ Kalah |
| ✂️ | ✂️ | 🤝 Seri |

**Strategi:**
- Komputar memilih secara acak (tidak ada pola)
- Tidak ada strategi yang "benar" - itu permainan keberuntungan
- Coba pantau win/loss rate Anda

---

## 4️⃣ Pembuat Kode QR

**Cara Jalankan:**
```bash
python -m src.games.qr_generator
```

**Tujuan:** Membuat kode QR dari teks atau URL.

**Gameplay:**

```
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

**Penjelasan:**

1. **Input URL/Teks:** Masukkan URL atau teks apapun
   - Contoh URL: `https://www.github.com`, `https://www.google.com`
   - Contoh teks: `Hello World`, `My Name is John`

2. **Nama File:** Nama file output (opsional)
   - Kosong = `qrcode.png` (default)
   - Custom = `my_qr.png`, `facebook.png`, dll
   - Format harus `.png`

3. **Output:** File PNG tersimpan di folder yang sama dengan script

**Cara Menggunakan QR Code:**

1. Buka QR code dengan smartphone Anda
2. Gunakan built-in camera atau QR reader app
3. Arahkan ke QR code
4. Tap notifikasi untuk buka link atau teks

**Contoh Use Cases:**

```
1. Buat QR code dari link CV:
   Masukkan: https://portfolio-saya.com
   Nama file: cv_link.png
   → Share file ke recruiter

2. Buat QR code dari nomor WhatsApp:
   Masukkan: https://wa.me/6281234567890
   Nama file: wa_contact.png
   → Orang bisa direct message via QR

3. Buat QR code dari WiFi:
   Masukkan: WiFi SSID dan password
   Nama file: wifi_qr.png
   → Orang bisa langsung connect

4. Buat QR code dari Event:
   Masukkan: https://event.com/register?id=123
   Nama file: event_2024.png
   → Event flyer dengan QR untuk register
```

**Tips:**
- Nama file harus unik atau akan overwrite file lama
- Pastikan path folder valid
- QR code bisa discan dengan kebanyakan smartphone
- Online QR readers tersedia jika smartphone tidak support

---

## 💡 Tips & Trik

### Tips Umum

**1. Gunakan Tab Completion**
```bash
# Di terminal, ketik sebagian dan tekan Tab
python -m src.games.d<TAB>
# Akan menjadi: python -m src.games.dice_game
```

**2. Exit Program Dengan Cepat**
- Tekan `Ctrl + C` untuk force quit
- Atau jawab `n` saat ditanya "Mainkan lagi?"

**3. Simpan Output Game**
```bash
# Windows (redirect output ke file)
python -m src.games.guessing_game > hasil_game.txt

# macOS/Linux (sama)
python -m src.games.guessing_game > hasil_game.txt
```

**4. Run Multiple Games Sekaligus**
```bash
# Jalankan di terminal berbeda atau:
python -m src.games.dice_game &      # Background
python -m src.games.guessing_game    # Foreground
```

### Tips Per Game

**Game Lempar Dadu:**
- Lempar berkali-kali dan catat untuk belajar probabilitas
- Hitung mana kombinasi yang paling sering muncul
- Gunakan untuk pembelajaran Statistics

**Game Tebak Angka:**
- Challenge diri sendiri: selesaikan dalam 7 tebakan
- Gunakan Binary Search untuk strategy
- Catat best score Anda

**Gunting Batu Kertas:**
- Mainkan dengan teman (bergantian device)
- Track win/loss/draw statistics
- Cek apakah komputer benar-benar random

**Pembuat Kode QR:**
- Gunakan untuk project lain (CV, portfolio, etc)
- Bagikan link panjang dalam format QR yang simple
- Bisa generate multiple QR untuk campaign tracking

---

## 🎯 Challenge Ideas

1. **Challenge: Beat the Algorithm**
   - Coba pattern matching di Rock-Paper-Scissors
   - Apakah komputer truly random?

2. **Challenge: Speed Run**
   - Tebak angka dalam 5 tebakan
   - Timer yourself untuk track progress

3. **Challenge: QR Master**
   - Generate 10 QR codes dengan berbagai data
   - Scan semuanya dan verify hasilnya

4. **Challenge: Statistic Gathering**
   - Lempar dadu 100x, catat hasilnya
   - Analisis distribusi probabilitas

---

## 🐛 Common Issues & Fixes

**Q: Program tidak menerima input**
A: Pastikan cursor berada di terminal, kemudian tekan Enter setelah input

**Q: QR code tidak terbuka**
A: Gunakan online QR reader jika smartphone tidak support native scanning

**Q: Virtual environment error**
A: Pastikan `.venv` sudah aktif sebelum jalankan program

**Q: File permissions error**
A: Jalankan terminal as administrator atau chmod +x file

---

**Happy Gaming! Enjoy PROJECT RPL! 🎉**
