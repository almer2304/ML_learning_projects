"""
load_data.py
Tugasnya cuma satu: download dataset dan load jadi DataFrame.
"""

import pathlib
import urllib.request
import pandas as pd

URL = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
DATA_DIR = pathlib.Path(__file__).parent / "data"
DATA_PATH = DATA_DIR / "titanic.csv"

def download_dataset()->pd.DataFrame:
    """
    Download dataset Titanic dari internet jika belum ada di lokal.
    Kalau sudah ada, langsung load saja — tidak download ulang.

    Kapan dipakai:
        Setiap kali kamu butuh data mentah untuk diproses.
        Dipanggil pertama kali di train.py dan di app.py.

    Returns:
        pd.DataFrame — tabel data mentah, belum diproses sama sekali.
    """
    DATA_DIR.mkdir(exist_ok=True)

    if not DATA_PATH.exists():
        print("Downloading datasets....")
        urllib.request.urlretrieve(URL, DATA_PATH)
        print(f"Save data {DATA_PATH}")

    return pd.read_csv(DATA_PATH)

# Baris ini yang MENJALANKAN function di atas
if __name__ == "__main__":
    df = download_dataset()
    print(df.head())        # tampilkan 5 baris pertama
    print(df.shape)         # tampilkan ukuran data (baris x kolom)
    print(df.info())        # tampilkan info tiap kolom