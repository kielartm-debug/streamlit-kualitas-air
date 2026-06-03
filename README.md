# 💧 Pengolahan Data Kualitas Air Menggunakan Metode Perhitungan TSS, TDS, dan pH

## 📖 Deskripsi Aplikasi

Aplikasi web ini dibangun menggunakan **Python** dan **Streamlit** untuk menganalisis dan mengklasifikasikan kualitas air berdasarkan tiga parameter utama:

- **TSS (Total Suspended Solids)**: Padatan tersuspensi dalam air
- **TDS (Total Dissolved Solids)**: Padatan terlarut dalam air  
- **pH**: Tingkat keasaman atau kebasaan air

Aplikasi ini dirancang sebagai project mata kuliah **Logika Pemrograman Komputer** dan dapat dijalankan secara lokal maupun di-deploy ke **Streamlit Community Cloud**.

## ✨ Fitur Aplikasi

1. **Tampilan Utama yang Rapi**
   - Desain minimalis dan user-friendly
   - Navigasi mudah dengan sidebar

2. **Input Data Interaktif**
   - Form input di sidebar untuk nama sampel air
   - Input nilai TSS, TDS, dan pH dengan validasi

3. **Tombol Proses Data**
   - Memproses dan menganalisis input pengguna secara real-time

4. **Hasil Analisis Komprehensif**
   - Menampilkan data input pengguna
   - Klasifikasi TSS, TDS, dan pH
   - Kesimpulan kualitas air secara umum
   - Timestamp tanggal dan waktu analisis

5. **Tabel Hasil**
   - Tampilan tabel rapi menggunakan pandas DataFrame

6. **Fitur Download**
   - Download hasil analisis dalam format CSV

7. **Panduan Klasifikasi**
   - Menampilkan panduan klasifikasi parameter saat aplikasi dibuka

## 📊 Aturan Klasifikasi

### pH (Derajat Keasaman)
| Rentang | Status | Keterangan |
|---------|--------|-----------|
| < 6.5 | 🔴 Asam | Tidak Sesuai Standar |
| 6.5 - 8.5 | 🟢 Normal | Sesuai Standar |
| > 8.5 | 🔴 Basa | Tidak Sesuai Standar |

### TDS (Total Dissolved Solids) dalam mg/L
| Rentang | Status | Keterangan |
|---------|--------|-----------|
| ≤ 500 | 🟢 Baik | Kualitas Baik |
| 501 - 1000 | 🟡 Sedang | Kualitas Sedang |
| > 1000 | 🔴 Buruk | Kualitas Buruk |

### TSS (Total Suspended Solids) dalam mg/L
| Rentang | Status | Keterangan |
|---------|--------|-----------|
| ≤ 50 | 🟢 Baik | Kualitas Baik |
| 51 - 150 | 🟡 Sedang | Kualitas Sedang |
| > 150 | 🔴 Buruk | Kualitas Buruk |

### Kesimpulan Kualitas Air
- **Semua Parameter Baik/Normal**: "Kualitas air tergolong baik" ✅
- **Ada Parameter Sedang/Tidak Sesuai**: "Kualitas air perlu diperhatikan" ⚠️
- **Ada Parameter Buruk**: "Kualitas air tidak layak dan perlu pengolahan lebih lanjut" ❌

## 🚀 Cara Menjalankan Aplikasi

### Prasyarat
- Python 3.7 atau lebih tinggi
- pip (Python package manager)

### Langkah-Langkah Menjalankan Lokal

1. **Clone atau download project ini**
   ```bash
   git clone https://github.com/username/streamlit-kualitas-air.git
   cd streamlit-kualitas-air
   ```

2. **Buat virtual environment (opsional tapi recommended)**
   ```bash
   # Untuk macOS/Linux
   python3 -m venv venv
   source venv/bin/activate

   # Untuk Windows
   python -m venv venv
   venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Jalankan aplikasi**
   ```bash
   streamlit run app.py
   ```

5. **Akses aplikasi**
   - Aplikasi akan membuka di browser secara otomatis pada URL: `http://localhost:8501`
   - Jika tidak, buka browser dan kunjungi URL tersebut

## 📤 Cara Deploy ke Streamlit Community Cloud

### Persiapan Repository GitHub

1. **Buat repository di GitHub**
   - Buka [GitHub](https://github.com)
   - Klik "New repository"
   - Beri nama repository (contoh: `streamlit-kualitas-air`)
   - Pilih "Public" untuk membuat repository publik
   - Klik "Create repository"

2. **Push project ke GitHub**
   ```bash
   # Inisialisasi git (jika belum)
   git init
   
   # Tambahkan file
   git add .
   
   # Commit
   git commit -m "Initial commit - Aplikasi Kualitas Air"
   
   # Tambahkan remote repository
   git remote add origin https://github.com/username/streamlit-kualitas-air.git
   
   # Push ke GitHub
   git branch -M main
   git push -u origin main
   ```

### Deploy ke Streamlit Community Cloud

1. **Kunjungi Streamlit Community Cloud**
   - Buka [Streamlit Community Cloud](https://share.streamlit.io)
   - Login dengan akun GitHub Anda

2. **Deploy aplikasi**
   - Klik "New app"
   - Pilih repository: `streamlit-kualitas-air`
   - Pilih branch: `main`
   - Masukkan path file: `app.py`
   - Klik "Deploy"

3. **Tunggu proses deployment**
   - Streamlit akan memproses dan men-deploy aplikasi Anda
   - Setelah selesai, aplikasi dapat diakses melalui URL publik

4. **Bagikan URL aplikasi**
   - URL aplikasi akan ditampilkan dalam format: `https://username-streamlit-kualitas-air.streamlit.app`

## 📁 Struktur File

```
streamlit-kualitas-air/
├── app.py                 # File aplikasi utama Streamlit
├── requirements.txt       # Daftar dependencies Python
└── README.md             # Dokumentasi project ini
```

## 🛠️ Teknologi yang Digunakan

- **Python 3.7+**: Bahasa pemrograman utama
- **Streamlit**: Framework untuk membuat web app tanpa perlu HTML/CSS/JavaScript
- **Pandas**: Library untuk manipulasi dan analisis data
- **Datetime**: Module untuk handling tanggal dan waktu

## 📝 Contoh Penggunaan

1. Masukkan data sampel air di sidebar:
   - Nama Sampel: "Air Sumur Rumah"
   - TSS: 40 mg/L
   - TDS: 450 mg/L
   - pH: 7.2

2. Klik tombol "🔍 Proses Data"

3. Lihat hasil analisis:
   - Klasifikasi TSS: 🟢 Baik
   - Klasifikasi TDS: 🟢 Baik
   - Klasifikasi pH: 🟢 Normal (Sesuai Standar)
   - Kesimpulan: "Kualitas air tergolong baik" ✅

4. Download hasil dalam format CSV jika diperlukan

## ⚖️ Lisensi

Project ini dibuat untuk keperluan akademis (Mata Kuliah Logika Pemrograman Komputer). Silakan gunakan dan modifikasi sesuai kebutuhan Anda.

## 👨‍💻 Penulis

**Mahasiswa/Mahasiswi Logika Pemrograman Komputer**

---

## 📞 Dukungan

Jika ada pertanyaan atau masalah:
1. Baca dokumentasi Streamlit: [docs.streamlit.io](https://docs.streamlit.io)
2. Check GitHub Issues jika ada kesalahan
3. Hubungi dosen/asisten praktikum untuk bantuan akademis

---

**Terakhir diupdate**: Desember 2024  
**Status**: Siap untuk deployment
