import pandas as pd
import math
import zipfile
import os
import argparse

def process_file(file_path, chunk_size, skip_rows):
    # Cek apakah file ada
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' tidak ditemukan.")
        return

    print(f"Membaca file: {file_path}...")
    
    # Deteksi ekstensi file untuk menentukan cara membacanya
    ext = os.path.splitext(file_path)[1].lower()
    
    try:
        if ext == '.csv':
            df = pd.read_csv(file_path, skiprows=skip_rows)
        elif ext in ['.xlsx', '.xls']:
            df = pd.read_excel(file_path, skiprows=skip_rows)
        else:
            print("Error: Format file tidak didukung. Gunakan file .csv atau .xlsx")
            return
            
        num_chunks = math.ceil(len(df) / chunk_size)
        output_files = []
        
        # Mengambil nama asli file tanpa ekstensi untuk penamaan
        base_name = os.path.splitext(os.path.basename(file_path))[0]
        
        print(f"Total baris data: {len(df)}. Akan dipecah menjadi {num_chunks} file...")
        
        # Proses memecah data
        for i in range(num_chunks):
            start_idx = i * chunk_size
            end_idx = (i + 1) * chunk_size
            chunk = df.iloc[start_idx:end_idx]
            
            out_name = f"{base_name}_part_{i+1}.csv"
            chunk.to_csv(out_name, index=False)
            output_files.append(out_name)
            print(f" -> Dibuat: {out_name} ({len(chunk)} baris)")
            
        # Membuat file ZIP dan memasukkan file pecahan ke dalamnya
        zip_name = f"{base_name}_hasil_pecahan.zip"
        print(f"\nMengompres ke dalam {zip_name}...")
        with zipfile.ZipFile(zip_name, 'w') as zipf:
            for file in output_files:
                zipf.write(file)
                # Hapus file CSV pecahan agar folder tetap bersih (opsional)
                os.remove(file) 
                
        print(f"Selesai! Silakan cek file: {zip_name}")
        
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    # Pengaturan argumen CLI
    parser = argparse.ArgumentParser(description="Program untuk memecah data Excel/CSV menjadi beberapa file.")
    
    # Argumen wajib (nama file)
    parser.add_argument("filename", help="Nama file yang akan dipecah (contoh: data.xlsx atau data.csv)")
    
    # Argumen opsional
    parser.add_argument("--size", type=int, default=300, help="Jumlah baris per file pecahan (default: 300)")
    parser.add_argument("--skiprows", type=int, default=0, help="Jumlah baris header di atas tabel yang ingin dilewati (default: 0)")
    
    args = parser.parse_args()
    
    # Jalankan fungsi utama
    process_file(args.filename, args.size, args.skiprows)