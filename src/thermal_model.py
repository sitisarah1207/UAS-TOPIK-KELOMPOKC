def suhu_modul_noct(t_udara, irradiansi, noct=45.0):
    """Menghitung suhu modul PV dengan model NOCT.

    Parameter:
        t_udara (float): suhu udara (derajat C).
        irradiansi (float): iradiasi (W/m2).
        noct (float): nominal operating cell temperature (derajat C).

    Mengembalikan:
        float: suhu modul (derajat C).
    """
    return t_udara + (noct - 20.0) / 800.0 * irradiansi
