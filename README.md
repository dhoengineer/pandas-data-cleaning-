# Pandas Data Cleaning — Customer Call List

Proyek latihan *data cleaning* menggunakan **Pandas** dan **NumPy** di Python untuk merapikan daftar panggilan pelanggan (`Customer Call List.xlsx`) beserta catatan eksperimen di Jupyter Notebook dan skrip Python.

## Struktur Proyek

- `cl.py` — Skrip Python untuk proses pembersihan dan standarisasi data pelanggan.
- `ai.py` — File skrip/eksperimen tambahan di folder proyek.
- `Customer Call List.xlsx` — Dataset input daftar pelanggan.
- `Pandas 101 - Data Cleaning in Pandas.ipynb` — Notebook latihan langkah demi langkah *data cleaning* dengan Pandas.

## Ringkasan Tahapan Data Cleaning

1. **Menghapus duplikat & kolom tidak terpakai** — Membersihkan baris duplikat (`drop_duplicates()`) dan membuang kolom yang tidak diperlukan (`drop(...)`).
2. **Merapikan teks & karakter berlebih** — Membersihkan spasi serta karakter tanda baca/simbol tidak diinginkan pada kolom teks (seperti `Last_Name`) menggunakan `str.strip()`, `str.lstrip()`, dan `str.rstrip()`.
3. **Standarisasi & pemformatan nomor telepon** — Menghapus karakter non-alfanumerik dengan regex, memformat pola nomor telepon, dan membersihkan sisa tanda hubung atau nilai kosong/NaN.
4. **Memecah kolom alamat** — Memisahkan kolom `Address` menjadi beberapa kolom terpisah (`Street_Address`, `State`, `Zip_Code`) menggunakan `str.split(..., expand=True)`.
5. **Menyeragamkan nilai kategori & menangani nilai kosong** — Menstandarkan nilai seperti `"Yes"` menjadi `"Y"` pada kolom kategori, serta menangani nilai `NaN` / string kosong.
6. **Filter pelanggan yang tidak ingin dihubungi & tanpa nomor telepon** — Menghapus baris dengan status `Do_Not_Contact` (`"Yes"` / `"Y"`) serta baris yang nomor teleponnya kosong.

## Cara Menjalankan

Pastikan `pandas`, `numpy`, dan `openpyxl` sudah terpasang di lingkungan Python kamu:

```bash
pip install pandas numpy openpyxl
