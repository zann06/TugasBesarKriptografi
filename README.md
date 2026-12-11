<div align="center">

<img src="docs/lab-kriptografi.svg" alt="Logo chip berpiksel Lab Kriptografi" width="128" height="128">

# Lab Kriptografi

**Tugas Besar Kriptografi · Modified Blowfish dan Steganografi Citra**

Enkripsi pesan teks, sisipkan ciphertext ke citra dengan Key-Based Random LSB, lalu ukur perubahan pada citra hasil.

**[Buka demo GitHub Pages](https://zann06.github.io/TugasBesarKriptografi/)** · [Jalankan di lokal](#menjalankan-di-lokal) · [Lihat hasil pengujian](#pengujian)

[![Demo GitHub Pages](https://img.shields.io/badge/Demo-GitHub%20Pages-237A57?logo=github&logoColor=white&labelColor=222923)](https://zann06.github.io/TugasBesarKriptografi/)
[![Deploy GitHub Pages](https://github.com/zann06/TugasBesarKriptografi/actions/workflows/pages.yml/badge.svg?branch=main)](https://github.com/zann06/TugasBesarKriptografi/actions/workflows/pages.yml)
[![Pengujian lokal 31 dari 31 lulus](https://img.shields.io/badge/Uji%20lokal-31%2F31%20lulus-237A57?labelColor=222923)](#pengujian)

[![Python 3.9 atau lebih baru](https://img.shields.io/badge/Python-3.9%2B-326A98?logo=python&logoColor=white&labelColor=222923)](#menjalankan-di-lokal)
[![Flask 3.0 atau lebih baru](https://img.shields.io/badge/Flask-3.0%2B-465A6E?logo=flask&logoColor=white&labelColor=222923)](app.py)
[![Pyodide](https://img.shields.io/badge/Pyodide-WebAssembly-6250A1?logo=webassembly&logoColor=white&labelColor=222923)](pages/crypto-worker.js)
[![JavaScript](https://img.shields.io/badge/JavaScript-antarmuka-80630A?logo=javascript&logoColor=white&labelColor=222923)](static/crypto.js)
[![NumPy](https://img.shields.io/badge/NumPy-piksel-326A98?logo=numpy&logoColor=white&labelColor=222923)](metrics.py)
[![Pillow](https://img.shields.io/badge/Pillow-citra-465A6E?labelColor=222923)](crypto_operations.py)

[![Modified Blowfish dengan ROTL32](https://img.shields.io/badge/Modified%20Blowfish-ROTL32-237A57?labelColor=222923)](#blowfish-standar-dan-modified)
[![Blowfish Standar 16 putaran](https://img.shields.io/badge/Blowfish%20Standar-16%20putaran-237A57?labelColor=222923)](#blowfish-standar-dan-modified)
[![Key-Based Random LSB](https://img.shields.io/badge/Steganografi-Random%20LSB-237A57?labelColor=222923)](#key-based-random-lsb)
[![SHA-256 untuk seed PRNG](https://img.shields.io/badge/Seed-SHA--256-237A57?labelColor=222923)](random_lsb.py)
[![Format PNG dan BMP](https://img.shields.io/badge/Format-PNG%20%2F%20BMP-237A57?labelColor=222923)](#panduan-demo)

</div>

<p align="center">
  <img src="docs/01-halaman-awal.png" alt="Halaman Lab Kriptografi dengan tab Pengirim, Penerima, dan Pembanding" width="780">
</p>

## Panduan demo

Demo publik menjalankan Python lewat Pyodide. Proses pertama mengunduh runtime dan dependensi. Pesan, kunci, dan citra diproses langsung di browser.

1. **Pengirim.** Tulis pesan, masukkan kunci sepanjang 1–56 byte UTF-8, lalu pilih citra penampung PNG atau BMP. Klik **Enkripsi & sisipkan pesan**. Hasil untuk kedua varian tersedia di panel yang sama. Pilih **Modified Blowfish** atau **Blowfish Standar** untuk melihat ciphertext, metrik, dan mengunduh citra stego sebagai PNG.
2. **Penerima.** Unggah PNG hasil tadi, masukkan kunci yang sama, lalu klik **Ekstrak & dekripsi pesan**. Aplikasi mencoba kedua varian secara otomatis dan menampilkan pesan serta varian yang terdeteksi.
3. **Pembanding.** Dari hasil enkripsi, klik **Bandingkan dengan citra asli** untuk membandingkan citra penampung dengan varian stego yang aktif. Di tab **Pembanding**, dua citra berdimensi sama juga bisa dipilih secara manual. Peta selisih menandai piksel yang berubah dengan warna merah.

Gunakan berkas stego hasil unduhan saat dekripsi. Saat membagikannya, kirim sebagai file atau dokumen agar kompresi gambar seperti JPEG tidak mengubah bit yang membawa pesan.

<details>
<summary>Galeri pengirim dan penerima</summary>

| Form pengirim | Hasil Modified Blowfish |
| --- | --- |
| ![Form pengirim yang sudah terisi](docs/02-form-terisi.png) | ![Hasil enkripsi dan penyisipan Modified Blowfish](docs/03-hasil-enkripsi.png) |

| Hasil Blowfish Standar | Hasil dekripsi |
| --- | --- |
| ![Hasil enkripsi dan penyisipan Blowfish Standar](docs/04-varian-standar.png) | ![Pesan yang berhasil dipulihkan](docs/07-hasil-dekripsi.png) |

</details>

<details>
<summary>Galeri evaluasi dan pembanding citra</summary>

![Tabel evaluasi kedua varian Blowfish](docs/05-tabel-evaluasi.png)

| Cover, stego, dan peta selisih | Peta selisih diperbesar 8× |
| --- | --- |
| ![Tab Pembanding dengan metrik perubahan citra](docs/06-pembanding.png) | ![Piksel yang berubah ditandai merah](docs/09-zoom-peta-selisih.png) |

Pada contoh di atas, penyisipan mengubah 179 dari 540.000 piksel (0,0331%) dan menghasilkan PSNR 87,70 dB.

</details>

## Menjalankan di lokal

Siapkan Git dan Python 3.9 atau lebih baru. Python 3.12 digunakan untuk pengujian proyek ini. Dependensi lokal mencakup Flask untuk aplikasi web, Pillow untuk pemrosesan citra, dan NumPy untuk operasi piksel.

### Windows (PowerShell)

```powershell
git clone https://github.com/zann06/TugasBesarKriptografi.git
cd TugasBesarKriptografi
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe app.py
```

### macOS dan Linux

```bash
git clone https://github.com/zann06/TugasBesarKriptografi.git
cd TugasBesarKriptografi
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python app.py
```

Buka [http://127.0.0.1:5000](http://127.0.0.1:5000). Untuk menghentikan Flask, tekan **Ctrl+C** di terminal.

## Metode

```mermaid
flowchart LR
    A["Pesan UTF-8"] --> B["Padding PKCS#7"]
    B --> C["Blowfish Standar atau Modified"]
    C --> D["Header panjang + ciphertext"]
    D --> E["Penyisipan Key-Based Random LSB"]
    F["Citra penampung"] --> E
    E --> G["Citra stego PNG"]
```

### Blowfish Standar dan Modified

Kedua varian memproses blok 64-bit melalui jaringan Feistel 16 putaran. Padding PKCS#7 membuat panjang pesan menjadi kelipatan 8 byte. Varian Modified menambahkan rotasi kiri pada keluaran fungsi `F`. Besarnya rotasi berasal dari lima bit terendah subkunci putaran `P[i]`.

```text
F(x)        = ((((S1[a] + S2[b]) mod 2^32) XOR S3[c]) + S4[d]) mod 2^32
F'(x, P[i]) = ROTL32(F(x), P[i] mod 32)
```

### Key-Based Random LSB

SHA-256 dari kunci rahasia menghasilkan seed untuk pengacakan Fisher–Yates parsial. Urutan indeks kanal RGB yang dihasilkan menentukan lokasi penyisipan satu bit per kanal. Payload terdiri dari header 32-bit yang menyimpan panjang ciphertext, diikuti ciphertext itu sendiri.

Dengan kunci yang sama, penerima dapat mengulang urutan indeks untuk membaca header dan mengekstrak ciphertext. Aplikasi memeriksa panjang payload, padding PKCS#7, dan hasil dekode UTF-8 saat mencoba memulihkan pesan.

Batas kapasitas ciphertext adalah `floor(lebar × tinggi × 3 / 8) − 4` byte sebelum pembulatan ke ukuran blok. Citra 800 × 600 piksel menyediakan ruang untuk sekitar 180 kB ciphertext. Ruang untuk pesan asli juga dipengaruhi oleh padding.

## Metrik evaluasi

| Metrik | Yang diukur |
| --- | --- |
| **MSE** | Rata-rata kuadrat selisih nilai kanal RGB antara citra penampung dan stego. Nilai 0 berarti keduanya identik pada kanal RGB. |
| **PSNR** | Rasio dalam desibel, dihitung dengan `10 × log10(255² / MSE)`. Nilai yang lebih tinggi menunjukkan selisih piksel yang lebih kecil. |
| **Piksel berubah** | Jumlah dan proporsi piksel dengan sedikitnya satu kanal RGB berubah. |
| **Avalanche effect** | Persentase bit ciphertext yang berubah ketika satu bit masukan diubah. Tolok ukur rata-ratanya mendekati 50%. |
| **Waktu proses** | Durasi penyiapan kunci dan enkripsi, serta durasi keseluruhan hingga penyisipan ke citra. |

Tabel di aplikasi mengukur avalanche effect dengan membalik satu bit pada blok pertama pesan dan membandingkan dua blok ciphertext 64-bit. Skrip pengujian lengkap mengulang pengukuran untuk 64 posisi bit. Hasilnya menggambarkan difusi pada sampel uji.

## Pengujian

Jalankan dari folder repo dengan interpreter virtual environment yang digunakan saat instalasi.

**Windows (PowerShell)**

```powershell
.\.venv\Scripts\python.exe test_evaluation.py
.\.venv\Scripts\python.exe test_lengkap.py
```

**macOS dan Linux**

```bash
.venv/bin/python test_evaluation.py
.venv/bin/python test_lengkap.py
```

| Skrip | Cakupan |
| --- | --- |
| [`test_evaluation.py`](test_evaluation.py) | Uji alur enkripsi, penyisipan, ekstraksi, dan dekripsi untuk beberapa panjang pesan, disertai metrik dan uji kunci salah. |
| [`test_lengkap.py`](test_lengkap.py) | Uji kedua varian untuk variasi kunci, teks UTF-8, format dan ukuran citra, kapasitas, avalanche effect, serta penolakan kunci salah. |

Pada pengujian dengan Python 3.12, **31 dari 31 pemeriksaan lulus**. Rata-rata avalanche effect dari 64 perubahan satu bit pada plaintext adalah **49,05%** untuk Blowfish Standar dan **50,24%** untuk Modified Blowfish.

## Struktur proyek

Flask lokal melayani API web. Demo GitHub Pages menjalankan operasi Python yang sama melalui **Pyodide** di Web Worker.

| Komponen | Peran |
| --- | --- |
| [`app.py`](app.py) | Halaman utama Flask dan endpoint `POST /api/encode`, `POST /api/decode`, serta `POST /api/compare`. |
| [`crypto_operations.py`](crypto_operations.py) | Alur enkripsi, dekripsi, dan pembanding yang dipakai oleh kedua cara menjalankan aplikasi. |
| [`modified_blowfish.py`](modified_blowfish.py), [`random_lsb.py`](random_lsb.py), [`metrics.py`](metrics.py) | Implementasi algoritma dan metrik evaluasi. |
| [`templates/`](templates/), [`static/`](static/) | Antarmuka dan aset bersama. |
| [`pages/`](pages/), [workflow GitHub Pages](.github/workflows/pages.yml) | Web Worker dan build demo statis. GitHub Actions menerbitkan hasilnya saat ada push ke `main`. |
| [`docs/`](docs/) | Tangkapan layar aplikasi dan hasil contoh. |

Konfigurasi Docker untuk Flask tersedia di [`Dockerfile`](Dockerfile). Panduan instalasi untuk Hugging Face tersedia di [`DEPLOY-HF.md`](DEPLOY-HF.md).

## Pemecahan masalah

| Gejala | Langkah |
| --- | --- |
| Demo berhenti saat memuat mesin Python | Pastikan koneksi internet aktif, lalu muat ulang halaman dan coba kembali. |
| Citra tidak cukup untuk menyisipkan pesan | Gunakan PNG atau BMP dengan dimensi lebih besar atau pendekkan pesan. |
| Pesan gagal dipulihkan | Periksa kunci hingga huruf besar dan kecilnya, lalu gunakan berkas stego asli yang belum dikonversi atau dikompresi. |
| `ModuleNotFoundError` saat menjalankan Flask | Instal kembali `requirements.txt` dengan interpreter `.venv` yang digunakan untuk menjalankan aplikasi. |
| Port `5000` sudah digunakan | Hentikan proses yang memakai port itu atau jalankan `python -m flask --app app run --port 5001` melalui interpreter virtual environment. |

## Lisensi dan atribusi

Proyek ini dikembangkan untuk Tugas Besar mata kuliah Kriptografi. Font Space Grotesk menggunakan [SIL Open Font License](static/space-grotesk-OFL.txt).
