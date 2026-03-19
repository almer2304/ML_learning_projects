"""
eda.py — Exploratory Data Analysis (EDA)

KONSEP:
  Sebelum menyentuh model atau preprocessing, seorang data scientist
  WAJIB memahami datanya dulu. EDA adalah proses eksplorasi awal
  untuk menjawab pertanyaan:
    - Berapa banyak data yang kosong?
    - Seperti apa distribusi datanya?
    - Ada outlier tidak?
    - Fitur mana yang paling berkorelasi dengan target?

  Tanpa EDA, preprocessing kita hanya tebak-tebakan.
"""

import pandas as pd
import numpy as np 
from load_data import download_dataset

def check_missing_values(df: pd.DataFrame):
    """
    Langkah PERTAMA yang harus selalu dilakukan saat dapat dataset baru.
    Menampilkan kolom mana yang punya nilai kosong, berapa banyak,
    dan berapa persennya.

    Kenapa penting:
        Kita tidak bisa tahu strategi pengisian yang tepat
        sebelum tahu SEBERAPA BANYAK data yang kosong.

        Aturan praktis:
          < 5%  → aman diisi dengan median/modus
          5-30% → hati-hati, pertimbangkan model imputation
          > 30% → pertimbangkan drop kolom atau buat flag biner
          > 70% → hampir pasti lebih baik dijadikan flag saja (seperti Cabin)
    """
    print("\n" + "="*50)
    print("  MISSING VALUES REPORT")
    print("="*50)

    missing_count = df.isnull().sum()
    missing_percentage = (missing_count / len(df) * 100).round(2)

    report = pd.DataFrame({
        "Missing Count": missing_count,
        "Missing %": missing_percentage,
        "Strategy": ""
    })

    # Tentukan strategi otomatis berdasarkan persentase dan tipe data
    for col in report.index:
        pct = report.loc[col, "Missing %"]
        if pct == 0:
            report.loc[col, "Strategy"] = "No action needed"
        elif pct < 5:
            dtype = df[col].dtype
            if dtype == object:
                report.loc[col, "Strategy"] = "Fill with Mode (modus)"
            else:
                report.loc[col, "Strategy"] = "Fill with Median"
        elif pct < 30:
            report.loc[col, "Strategy"] = "Fill with median/mode (carful)"
        elif pct < 70:
            report.loc[col, "Strategy"] = "Consider dropping or flag"
        else:
            report.loc[col, "Strategy"] = "❌ Too many missing — convert to flag"

    #Tampilkan hanya kolom yang relevan\
    print(report[["missing_count", "Missing %", "Strategy"]]).to_string()
    print()
