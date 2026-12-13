# =============================================================
# MODUL PEMBELAJARAN: DATA CLEANING DENGAN PANDAS
# Studi kasus: Customer Call List
# Tujuan akhir: daftar pelanggan yang bersih dan boleh ditelepon
# =============================================================

import pandas as pd
import numpy as np
import re  # opsional di sini, karena regex=True di Pandas tidak butuh import re

# Tampilkan semua kolom agar tabel tidak disingkat menjadi "..."
pd.set_option('display.max_columns', None)
# pd.set_option('display.width', 1000)  # agar tabel tidak terpotong ke bawah


# -------------------------------------------------------------
# 1. MEMBACA DATA
# -------------------------------------------------------------
# Huruf r (raw string) membuat tanda \ pada path dibaca apa adanya
df = pd.read_excel(r'C:\AI ENGINEER ROADMAP\AI ENGINEER CLASS\Pandas Cleaning Data\Customer Call List.xlsx')
print(df)
print()


# -------------------------------------------------------------
# 2. MENGHAPUS DATA DUPLIKAT
# -------------------------------------------------------------
# Hasilnya harus disimpan kembali ke df, kalau tidak df tidak berubah
df = df.drop_duplicates()
print(df)
print()


# -------------------------------------------------------------
# 3. MENGHAPUS KOLOM
# -------------------------------------------------------------
df = df.drop(columns = 'Not_Useful_Column')
print(df)
print()


# -------------------------------------------------------------
# 4. MEMBERSIHKAN KOLOM Last_Name
# -------------------------------------------------------------
# strip()  : membuang karakter di kiri DAN kanan (default: spasi)
# lstrip() : hanya di kiri
# rstrip() : hanya di kanan
print(df['Last_Name'].str.strip())  # contoh saja, hasilnya tidak disimpan
print()

# Cara 1: satu per satu (hanya ditampilkan, sebagai perbandingan)
print(df['Last_Name'].str.lstrip("..").str.lstrip("/").str.rstrip('_'))  # menghilangkan .. pada porter
print()

# Cara 2: lebih sederhana, sekali jalan (hasilnya disimpan)
# Catatan: isi strip() adalah KUMPULAN karakter, bukan sebuah kata.
# Jadi "./_" artinya buang semua titik, garis miring, dan underscore di ujung teks.
df['Last_Name'] = df['Last_Name'].str.strip("./_")
print(df)
print()


# -------------------------------------------------------------
# 5. FORMAT NOMOR TELEPON
# -------------------------------------------------------------
# Langkah 1: ubah semua nilai menjadi string DULU.
# Kalau tidak, nomor yang tersimpan sebagai angka di Excel
# akan berubah menjadi NaN (hilang) saat memakai .str
df["Phone_Number"] = df["Phone_Number"].apply(lambda x : str(x))

# Langkah 2: buang semua karakter selain huruf dan angka (regex)
# [^...] artinya "selain yang ada di dalam kurung"
df["Phone_Number"] = df["Phone_Number"].str.replace("[^a-zA-Z0-9]", "", regex = True)
print(df)
print()

# Langkah 3: susun ulang menjadi format 123-456-7890
df["Phone_Number"] = df["Phone_Number"].apply(lambda x : x[0:3] + "-" + x[3:6] + "-" + x[6:10])
print(df)
print()

# Langkah 4: bersihkan sisa dari data kosong
# data kosong -> "nan" -> "nan--"
# data "N/a"  -> "Na"  -> "Na--"
df["Phone_Number"] = df["Phone_Number"].str.replace("nan--", "", regex = True)
df["Phone_Number"] = df["Phone_Number"].str.replace("--", "")
df["Phone_Number"] = df["Phone_Number"].str.replace("Na", "")
print(df)
print()


# -------------------------------------------------------------
# 6. MEMECAH KOLOM Address
# -------------------------------------------------------------
# n = 2         : maksimal dipotong 2 kali (menghasilkan 3 bagian)
# expand = True : setiap bagian menjadi kolom sendiri
# Hati-hati: "df = df['Address'].str.split(...)" akan MENIMPA seluruh tabel
df[['Street_Address', 'State', 'Zip_Code']] = df["Address"].str.split(",", n = 2, expand = True)

# Tambahan: buang spasi yang tersisa setelah koma
df["State"] = df["State"].str.strip()
df["Zip_Code"] = df["Zip_Code"].str.strip()
print(df)
print()


# -------------------------------------------------------------
# 7. MENYERAGAMKAN Paying Customer
# -------------------------------------------------------------
df["Paying Customer"] = df["Paying Customer"].str.replace("Yes", "Y", regex = True)
df["Paying Customer"] = df["Paying Customer"].str.replace("No", "N", regex = True)
print(df)
print()


# -------------------------------------------------------------
# 8. MENANGANI NILAI KOSONG
# -------------------------------------------------------------
df = df.replace("N/a", "", regex = True)
df = df.replace("NaN", "", regex = True)  # tidak berpengaruh pada NaN asli, karena NaN bukan string
df = df.replace(np.nan, "")               # ini yang menghapus NaN asli (pakai numpy)
# Alternatif yang lebih umum: df = df.fillna("")
print(df)
print()


# -------------------------------------------------------------
# 9. MENGHAPUS PELANGGAN YANG TIDAK MAU DITELEPON
# -------------------------------------------------------------
# Periksa "Yes" DAN "Y", karena penulisan datanya bisa berbeda-beda
for x in df.index:
    if df.loc[x, "Do_Not_Contact"] in ["Yes", "Y"]:
        df.drop(x, inplace = True)

# Cara tanpa loop (lebih cepat untuk data besar):
# df = df[~df["Do_Not_Contact"].isin(["Yes", "Y"])]   # tanda ~ artinya "bukan"

print(f"do not contact dihapus:\n{df}")
print()


# -------------------------------------------------------------
# 10. MENGHAPUS BARIS TANPA NOMOR TELEPON
# -------------------------------------------------------------
for x in df.index:
    if df.loc[x, "Phone_Number"] == "":
        df.drop(x, inplace = True)

# Cara lain: dropna() hanya membuang NaN, BUKAN string kosong "".
# Jadi ubah dulu "" menjadi NaN:
# df = df.replace({"Phone_Number": {"": np.nan}}).dropna(subset = ["Phone_Number"])
#
# Pilih salah satu, jangan digabung:
#   df = df.dropna(subset = ["Phone_Number"])
#   df.dropna(subset = ["Phone_Number"], inplace = True)

print(f"phone number kosong dihapus:\n{df}")
print()


# -------------------------------------------------------------
# 11. MERESET INDEX
# -------------------------------------------------------------
# drop = True : index lama dibuang, tidak dijadikan kolom baru
df = df.reset_index(drop = True)
print(df)