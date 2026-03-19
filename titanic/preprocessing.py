"""
preprocessing.py
Membersihkan data mentah dan mengubahnya jadi format yang siap dipakai model ML.

KONSEP YANG KAMU PELAJARI DI SINI:
  - Missing values   : data yang kosong/NaN harus diisi atau dibuang
  - Feature engineering : bikin fitur baru dari data yang sudah ada
  - Encoding         : ubah teks → angka (model ML tidak bisa baca teks)
  - Scaling          : samakan skala semua angka supaya model tidak berat sebelah
"""

import numpy as np
import pandas as pd
from sklearn.preprocessing import StandardScaler

def handle_missing_values(df: pd.DataFrame)->pd.DataFrame:
    """
    Mengisi nilai yang kosong (NaN) di dalam dataset.

    KONSEP — Missing Values:
        Di dunia nyata, data hampir selalu tidak lengkap.
        Kita tidak bisa langsung kasih data kosong ke model ML — akan error.
        Solusinya ada dua pilihan:
          1. DROP  → buang baris/kolom yang kosong (berisiko kehilangan info)
          2. IMPUTE → isi dengan nilai perkiraan (mean, median, atau modus)

        Aturan praktis:
          - Kolom NUMERIK  → isi dengan median (lebih tahan terhadap outlier)
          - Kolom KATEGORI → isi dengan modus (nilai yang paling sering muncul)

    Kapan dipakai:
        Wajib dipakai sebelum encoding dan training.
        Kalau dilewati, model akan error atau hasil sangat buruk.

    Args:
        df: DataFrame mentah dari data_loader.

    Returns:
        DataFrame yang sudah tidak ada nilai kosongnya.
    """
    df = df.copy() 

    # 'Age' banyak yang kosong — isi dengan median usia penumpang
    # Kenapa median bukan mean? Karena median tidak terpengaruh outlier
    # (misal ada penumpang usia 80 tahun, mean jadi naik, median tidak)
    df["Age"] = df["Age"].fillna(df["Age"].median)

    # 'Embarked' (pelabuhan keberangkatan) — ada 2 baris kosong
    # Isi dengan modus = nilai yang paling sering muncul
    df["Embarked"] = df["Embarked"].fillna(df["Embarked"].mode()[0])

     # 'Fare' — hampir tidak ada yang kosong, tapi antisipasi saja
    df["Fare"] = df["Fare"].fillna(df["Fare"].median())

    # 'Cabin' — lebih dari 70% kosong, terlalu banyak untuk diisi
    # Kita tidak drop, tapi kita catat: "punya info cabin?" → 1/0
    df["Has_cabin"] = df["Cabin"].notna().astype(int)

    return df


