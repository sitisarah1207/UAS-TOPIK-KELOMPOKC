import pandas as pd


def baca_data(path):
    """Membaca file CSV data suhu modul PV.

    Parameter:
        path (str): lokasi file CSV.

    Mengembalikan:
        pandas.DataFrame: data hasil pembacaan.
    """
    return pd.read_csv(path)
