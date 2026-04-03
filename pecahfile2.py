import pandas as pd
import math
import zipfile
import os
import argparse

def process_file(file_path, chunk_size, skip_rows):
    if not os.path.exists(file_path):
        print(f"Error: File '{file_path}' tidak ditemukan.")
        return

    print(f"Membaca file: {file_path}...")
    
    ext = os.path.splitext(file_path)[1].lower()
    base_name = os.path.splitext(os.path.basename(file_path))[0]
    output_files = []
    
    try:
        if ext == '.csv':
            # Penanganan untuk format CSV biasa (hanya 1 sheet)
            df = pd.read_csv(file_path, skiprows=skip_rows)
            num_chunks = math.ceil(len(df) / chunk_size)
            print(f"Format CSV terdeteksi. Total baris: {len(df)}. Akan dipecah menjadi {num_chunks} file...")
            
            for i in range(num_chunks):
                start_idx = i * chunk_size
                end_idx = (i + 1) * chunk_size
                chunk = df.iloc[start_idx:end_idx]
                
                out_name = f"{base_name}_part_{i+1}.csv"
                chunk.to_csv(out_name, index=False)
                output_files.append(out_name)
                print(f" -> Dibuat: {out_name} ({len(chunk)} baris)")

        elif ext in ['.xlsx', '.xls']:
            # Penanganan untuk format Excel (Banyak Sheet)
            print("Format Excel terdeteksi. Membaca semua sheet yang ada...")
            
            # Membaca seluruh sheet. Parameter sheet_name=None menghasilkan dictionary {nama_sheet: dataframe}
            sheets = pd.read_excel(file_path, sheet_name=None, skiprows=skip_rows)
            
            for sheet_name, df in sheets.items():
                print(f"\n--- Memproses Sheet: '{sheet_name}' (Total baris: {len(df)}) ---")
                
                # Jika sheet kosong (misal hanya ada header), lewati
                if len(df) == 0:
                    print(f" -> Sheet '{sheet_name}' kosong, dilewati.")
                    continue

                num_chunks = math.ceil(len(df) / chunk_size)
                
                for i in range(num_chunks):
                    start_idx = i * chunk_size
                    end_idx = (i + 1) * chunk_size
                    chunk = df.iloc[start_idx:end_idx]
                    
                    # Membersihkan nama sheet agar aman dijadikan nama file
                    safe_sheet_name = "".join([c for c in sheet_name if c.isalnum() or c in (' ', '-', '_')]).strip()
                    
                    # Format nama: NamaFileAsli_NamaSheet_part_1.csv
                    out_name = f"{base_name}_{safe_sheet_name}_part_{i+1}.csv"
                    chunk.to_csv(out_name, index=False)
                    output_files.append(out_name)
                    print(f"   -> Dibuat: {out_name} ({len(chunk)} baris)")
        else:
            print("Error: Format file tidak didukung. Gunakan file .csv atau .xlsx")
            return

        # Cek apakah ada file yang berhasil diproses
        if not output_files:
            print("Tidak ada data yang berhasil diproses.")
            return

        # Membuat file ZIP dan memasukkan file pecahan ke dalamnya
        zip_name = f"{base_name}_hasil_pecahan.zip"
        print(f"\nMengompres total {len(output_files)} file ke dalam {zip_name}...")
        with zipfile.ZipFile(zip_name, 'w') as zipf:
            for file in output_files:
                zipf.write(file)
                # Hapus file CSV pecahan agar folder tetap bersih
                os.remove(file) 
                
        print(f"\nSelesai! Silakan cek file: {zip_name}")
        
    except Exception as e:
        print(f"Terjadi kesalahan: {e}")

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Program memecah data Excel (multi-sheet) menjadi beberapa file.")
    
    parser.add_argument("filename", help="Nama file yang akan dipecah (contoh: data.xlsx)")
    parser.add_argument("--size", type=int, default=300, help="Jumlah baris per file pecahan (default: 300)")
    parser.add_argument("--skiprows", type=int, default=0, help="Jumlah baris header yang dilewati (default: 0)")
    
    args = parser.parse_args()
    process_file(args.filename, args.size, args.skiprows)