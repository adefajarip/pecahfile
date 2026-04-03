import streamlit as st
import pandas as pd
import math
import zipfile
import io
import os

# Konfigurasi Halaman Web
st.set_page_config(page_title="Pemecah Data Excel/CSV", page_icon="✂️", layout="centered")

st.title("✂️ Aplikasi Pemecah File Excel & CSV")
st.write("Unggah file Excel (bisa multi-sheet) atau CSV Anda. Aplikasi ini akan memecahnya menjadi beberapa file kecil dan merangkumnya dalam format ZIP.")

st.markdown("---")

# 1. Area Unggah File
uploaded_file = st.file_uploader("Pilih file Excel (.xlsx) atau CSV (.csv)", type=['csv', 'xlsx', 'xls'])

# 2. Area Pengaturan
col1, col2 = st.columns(2)
with col1:
    chunk_size = st.number_input("Jumlah maksimal baris per file", min_value=1, value=300, help="Data akan dipotong setiap sekian baris.")
with col2:
    skip_rows = st.number_input("Lewati baris awal (Header kosong)", min_value=0, value=0, help="Isi dengan angka jika ada judul/baris kosong sebelum tabel utama (misal: 4).")

st.markdown("---")

# 3. Proses Eksekusi
if uploaded_file is not None:
    if st.button("🚀 Proses File Sekarang", use_container_width=True):
        with st.spinner('Sedang memproses dan merapikan data Anda...'):
            try:
                # Membuat buffer ZIP di dalam memori (tanpa menyimpan file sampah di komputer)
                zip_buffer = io.BytesIO()
                
                # Mendapatkan nama dasar file dan ekstensinya
                base_name = os.path.splitext(uploaded_file.name)[0]
                ext = os.path.splitext(uploaded_file.name)[1].lower()
                
                total_files_created = 0
                
                # Membuka ZIP di memori
                with zipfile.ZipFile(zip_buffer, "w", zipfile.ZIP_DEFLATED) as zip_file:
                    
                    if ext == '.csv':
                        df = pd.read_csv(uploaded_file, skiprows=skip_rows)
                        num_chunks = math.ceil(len(df) / chunk_size)
                        
                        for i in range(num_chunks):
                            chunk = df.iloc[i * chunk_size : (i + 1) * chunk_size]
                            out_name = f"{base_name}_part_{i+1}.csv"
                            
                            # Ubah dataframe langsung ke teks CSV tanpa disimpan ke disk
                            csv_data = chunk.to_csv(index=False, header=True)
                            zip_file.writestr(out_name, csv_data)
                            total_files_created += 1
                            
                    elif ext in ['.xlsx', '.xls']:
                        # Membaca seluruh sheet pada Excel
                        sheets = pd.read_excel(uploaded_file, sheet_name=None, skiprows=skip_rows)
                        
                        for sheet_name, df in sheets.items():
                            if len(df) == 0:
                                continue  # Lewati jika sheet kosong
                                
                            num_chunks = math.ceil(len(df) / chunk_size)
                            # Bersihkan nama sheet untuk menghindari error penamaan file
                            safe_sheet_name = "".join([c for c in sheet_name if c.isalnum() or c in (' ', '-', '_')]).strip()
                            
                            for i in range(num_chunks):
                                chunk = df.iloc[i * chunk_size : (i + 1) * chunk_size]
                                out_name = f"{base_name}_{safe_sheet_name}_part_{i+1}.csv"
                                
                                csv_data = chunk.to_csv(index=False, header=True)
                                zip_file.writestr(out_name, csv_data)
                                total_files_created += 1

                # 4. Tampilkan Hasil dan Tombol Unduh
                if total_files_created > 0:
                    st.success(f"✅ Selesai! Berhasil memecah data menjadi {total_files_created} file CSV.")
                    
                    st.download_button(
                        label="⬇️ Unduh Hasil Pecahan (Format ZIP)",
                        data=zip_buffer.getvalue(),
                        file_name=f"{base_name}_hasil_pecahan.zip",
                        mime="application/zip",
                        use_container_width=True
                    )
                else:
                    st.warning("⚠️ Tidak ada data yang berhasil diproses. Cek kembali isi file Anda.")

            except Exception as e:
                st.error(f"❌ Terjadi kesalahan saat membaca file: {e}")