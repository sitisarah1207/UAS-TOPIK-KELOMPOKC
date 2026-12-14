import pandas as pd


def baca_data(path):
    """Membaca file CSV data suhu modul PV.

    Parameter:
        path (str): lokasi file CSV.

    Mengembalikan:
        pandas.DataFrame: data hasil pembacaan.
    """
    return pd.read_csv(path)


def bersihkan_data(df, nama_kolom=None):
    """Membersihkan data suhu modul PV.

    Parameter:
        df (pandas.DataFrame): data mentah.
        nama_kolom (dict): pemetaan nama kolom asli ke
            datetime, G, T_amb, ws, dan T_mod.

    Mengembalikan:
        pandas.DataFrame: data bersih, diurutkan menurut waktu.
    """
    df = df.rename(columns=nama_kolom or {})
    wajib = ["datetime", "G", "T_amb", "ws", "T_mod"]
    kurang = [k for k in wajib if k not in df.columns]
    if kurang:
        raise ValueError(f"Kolom belum ada: {kurang}")

    df = df[wajib].copy()
    df["datetime"] = pd.to_datetime(df["datetime"])
    df = df.dropna().set_index("datetime").sort_index()
    return df[~df.index.duplicated()]
