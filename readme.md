# ✂️ Aplikasi Pemecah Data Excel & CSV (Data Splitter)

Program sederhana berbasis Python untuk memecah file Excel (`.xlsx`) multi-sheet atau CSV menjadi beberapa file berukuran lebih kecil dengan batasan baris tertentu. Aplikasi ini menyediakan dua mode: antarmuka web interaktif menggunakan Streamlit dan Command Line Interface (CLI).

## ✨ Fitur Utama
* **Dukungan Multi-format:** Membaca dan memproses file `.csv` serta `.xlsx`.
* **Multi-sheet Otomatis:** Otomatis mendeteksi dan memecah seluruh *sheet* yang ada di dalam file Excel.
* **Header Presisi:** Menjaga keutuhan *header* (nama kolom) di baris pertama pada setiap file pecahan.
* **Output Rapi:** Seluruh file hasil pecahan otomatis dikompres ke dalam satu file `.zip` agar mudah didistribusikan.
* **In-Memory Processing (Versi Web):** Memproses data langsung di dalam memori tanpa menyisakan file sampah di penyimpanan komputer Anda.

## 🛠️ Prasyarat
Pastikan Anda telah menginstal **Python 3.7** atau versi yang lebih baru di komputer Anda. Anda juga membutuhkan beberapa *library* Python berikut:
* `pandas` (untuk manipulasi data)
* `openpyxl` (untuk membaca file Excel)
* `streamlit` (untuk menjalankan versi Web/GUI)

## 📦 Cara Instalasi

1. Unduh atau *clone* repositori/folder ini ke komputer Anda.
2. Buka Terminal (Mac) atau Command Prompt/PowerShell (Windows).
3. Arahkan direktori ke folder tempat file ini berada.
4. Jalankan perintah berikut untuk menginstal semua *library* pendukung:

```bash
pip install pandas openpyxl streamlit


🚀 Cara Penggunaan
Terdapat dua cara untuk menjalankan program ini, sesuaikan dengan preferensi Anda:

Opsi A: Menjalankan Versi Web (Direkomendasikan)
Versi ini memiliki antarmuka grafis (GUI) yang ramah pengguna. Anda hanya perlu mengunggah file dan mengatur angkanya melalui browser.

Buka Terminal/CMD, arahkan ke folder program.

Jalankan perintah berikut:

Bash
streamlit run app.py
Browser akan otomatis terbuka.

Unggah file Anda, atur "Jumlah maksimal baris" dan "Lewati baris awal" (jika ada baris kosong/judul sebelum tabel), lalu klik tombol Proses File Sekarang.

Klik tombol unduh untuk menyimpan file .zip.

Opsi B: Menjalankan Versi CLI (Terminal)
Versi ini cocok untuk Anda yang terbiasa bekerja dengan command line atau ingin mengotomatisasi proses (scripting).

Buka Terminal/CMD, arahkan ke folder program.

Siapkan file Excel/CSV di folder yang sama.

Jalankan perintah dengan format berikut:

Bash
python pecahfile.py "Nama_File_Anda.xlsx" --size 300 --skiprows 4
"Nama_File_Anda.xlsx": Nama file yang akan dipecah (gunakan tanda kutip jika ada spasi).

--size 300: (Opsional) Memecah file per 300 baris. Secara bawaan (default) bernilai 300.

--skiprows 4: (Opsional) Mengabaikan 4 baris pertama di file Excel jika tabel utama baru dimulai di baris ke-5.

(Catatan untuk pengguna Mac: Jika perintah python tidak dikenali, gunakan python3)