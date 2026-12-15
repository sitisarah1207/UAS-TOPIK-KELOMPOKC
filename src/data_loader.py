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


def ambil_cuaca(lat, lon, tahun=2024):
    """Mengambil data cuaca per jam dari Open-Meteo (ERA5).

    Parameter:
        lat (float): lintang lokasi.
        lon (float): bujur lokasi.
        tahun (int): tahun data.

    Mengembalikan:
        pandas.DataFrame: kolom G (W/m2), T_amb (C), dan ws (m/s).
    """
    url = (
        "https://archive-api.open-meteo.com/v1/archive"
        f"?latitude={lat}&longitude={lon}"
        f"&start_date={tahun}-01-01&end_date={tahun}-12-31"
        "&hourly=shortwave_radiation,temperature_2m,wind_speed_10m"
        "&wind_speed_unit=ms&timezone=auto&format=csv"
    )
    df = pd.read_csv(url, skiprows=3)
    df.columns = ["datetime", "G", "T_amb", "ws"]
    df["datetime"] = pd.to_datetime(df["datetime"])
    return df.dropna().set_index("datetime")


def baca_netcdf(path, resolusi="10min", buang_januari=True):
    """Membaca dataset PV Module Operating Temperature (format NetCDF).

    Parameter:
        path (str): lokasi file .nc.
        resolusi (str): selang waktu rata-rata, misalnya "10min".
        buang_januari (bool): membuang Januari (ada periode tanpa data).

    Mengembalikan:
        pandas.DataFrame: kolom G (W/m2), T_amb (C), ws (m/s), T_mod (C),
        dan ir_down (W/m2), dengan indeks waktu.
    """
    import xarray as xr

    ds = xr.open_dataset(path)
    df = pd.DataFrame({
        "G": ds["poa_global"].to_series(),
        "T_amb": ds["temp_air"].to_series(),
        "ws": ds["wind_speed"].to_series(),
        # rata-rata keempat sensor suhu belakang modul
        "T_mod": ds["temp_pv"].mean(dim="position").to_series(),
        "ir_down": ds["ir_down"].to_series(),
    })
    df.index.name = "datetime"
    if resolusi:
        df = df.resample(resolusi).mean()
    df = df.dropna()
    if buang_januari:
        df = df[df.index.month != 1]
    return df
