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


def suhu_modul_faiman(t_udara, irradiansi, kecepatan_angin, u0=25.0, u1=6.84):
    """Menghitung suhu modul PV dengan model Faiman.

    Parameter:
        t_udara (float atau array): suhu udara (derajat C).
        irradiansi (float atau array): iradiasi (W/m2).
        kecepatan_angin (float atau array): kecepatan angin (m/s).
        u0 (float): koefisien rugi panas konstan (W/m2/K).
        u1 (float): koefisien rugi panas akibat angin (W s/m3/K).

    Mengembalikan:
        float atau array: suhu modul (derajat C).
    """
    return t_udara + irradiansi / (u0 + u1 * kecepatan_angin)


def kalibrasi_faiman(t_udara, irradiansi, kecepatan_angin, t_ukur):
    """Mencari u0 dan u1 model Faiman dengan kuadrat terkecil.

    Parameter:
        t_udara, irradiansi, kecepatan_angin: data masukan (array).
        t_ukur (array): suhu modul hasil pengukuran (derajat C).

    Mengembalikan:
        tuple: (u0, u1) hasil kalibrasi.
    """
    from scipy.optimize import least_squares

    def selisih(p):
        return suhu_modul_faiman(t_udara, irradiansi, kecepatan_angin, p[0], p[1]) - t_ukur

    hasil = least_squares(selisih, x0=[25.0, 6.84], bounds=([5.0, 0.0], [80.0, 30.0]))
    return float(hasil.x[0]), float(hasil.x[1])


def suhu_modul_dinamis(waktu_detik, t_udara, irradiansi, kecepatan_angin,
                       u0=25.0, u1=6.84, tau=500.0):
    """Menghitung suhu modul PV dengan model ODE orde satu.

    Suhu modul bergerak menuju suhu Faiman dengan konstanta waktu tau.

    Parameter:
        waktu_detik (array): waktu dalam detik, naik monoton.
        t_udara, irradiansi, kecepatan_angin: data masukan (array).
        u0, u1 (float): koefisien model Faiman.
        tau (float): konstanta waktu termal (detik).

    Mengembalikan:
        array: suhu modul (derajat C) pada setiap waktu.
    """
    import numpy as np
    from scipy.integrate import solve_ivp

    target = suhu_modul_faiman(t_udara, irradiansi, kecepatan_angin, u0, u1)

    def turunan(t, suhu):
        return (np.interp(t, waktu_detik, target) - suhu) / tau

    hasil = solve_ivp(turunan, (waktu_detik[0], waktu_detik[-1]), [target[0]],
                      t_eval=waktu_detik, max_step=tau)
    return hasil.y[0]
