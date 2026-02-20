import pandas as pd
import sys
import os

# Parquet dosyasının yolu
parquet_file_path = sys.argv[1]

# Excel dosyasının ismi
excel_file_path = parquet_file_path.replace(".parquet", ".xlsx")

# Parquet dosyasını oku
df = pd.read_parquet(parquet_file_path)

# Excel dosyasına yaz
df.to_excel(excel_file_path, index=False)

# Çıktıyı yazdırmak için
os.startfile(excel_file_path)  # Excel dosyasını çalıştır

print(
    f"Parquet dosyası başarıyla Excel'e dönüştürüldü ve {excel_file_path} olarak kaydedildi."
)
