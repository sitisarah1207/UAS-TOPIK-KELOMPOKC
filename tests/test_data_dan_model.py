import os
import sys

import pandas as pd
import pytest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))

from data_loader import baca_data, bersihkan_data
from thermal_model import suhu_modul_noct


def test_noct_tanpa_iradiasi_sama_dengan_suhu_udara():
    assert suhu_modul_noct(30.0, 0.0) == 30.0


def test_noct_pada_800_w_per_m2():
    # pada 800 W/m2 suhu modul = suhu udara + (NOCT - 20)
    assert suhu_modul_noct(20.0, 800.0, noct=45.0) == pytest.approx(45.0)


def test_baca_dan_bersihkan_data(tmp_path):
    csv = tmp_path / "contoh.csv"
    csv.write_text(
        "Timestamp,POA,Tamb,WS,Tmod\n"
        "2024-06-01 00:10:00,0,25,1.0,24\n"
        "2024-06-01 00:00:00,0,25,1.0,24\n"
        "2024-06-01 00:20:00,,25,1.0,24\n"
    )
    pemetaan = {"Timestamp": "datetime", "POA": "G", "Tamb": "T_amb",
                "WS": "ws", "Tmod": "T_mod"}
    df = bersihkan_data(baca_data(str(csv)), pemetaan)
    assert len(df) == 2  # baris dengan data kosong dibuang
    assert df.index.is_monotonic_increasing  # terurut menurut waktu
    assert list(df.columns) == ["G", "T_amb", "ws", "T_mod"]


def test_bersihkan_data_kolom_kurang():
    with pytest.raises(ValueError):
        bersihkan_data(pd.DataFrame({"G": [1]}))
