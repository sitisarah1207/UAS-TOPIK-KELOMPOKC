# Kalibrasi Model Suhu Modul PV (NOCT/Faiman vs ODE Dinamis) dengan Data Terukur dan Rugi Energi di Iklim Tropis Indonesia

Proyek akhir mata kuliah Komputasi Energi (Pertemuan 15), Kelompok C.
Proyek ini membandingkan model suhu modul PV steady-state (NOCT/Faiman) dengan
model dinamis berbasis ODE orde-1, mengkalibrasinya pada data terukur terbuka,
lalu menaksir rugi energi akibat suhu di beberapa lokasi di Indonesia.

## Pertanyaan Penelitian
Model suhu modul mana yang paling akurat terhadap data terukur, dan berapa
rugi energi akibat suhu di iklim tropis Indonesia?

## Anggota dan Peran
| Nama | Peran | File |
|---|---|---|
| Siti Sarah | Penulis | README.md, CONTRIBUTING.md, report/ |
| Lilis Japong | Pengolah data | src/data_loader.py |
| Andi Zulfikar Anope | Pemodel | src/thermal_model.py |
| Sahrul Wantogia | Analis dan visual | notebooks/01_eksplorasi.ipynb |

## Struktur Repo
- `src/` : kode (pembaca data, model suhu)
- `notebooks/` : eksplorasi dan analisis
- `figures/` : grafik hasil
- `report/` : naskah dan dokumen proyek
- `tests/` : pengujian fungsi

## Cara Menjalankan
    pip install -r requirements.txt
Data tidak disimpan di repo. Unduh melalui skrip di `src/data_loader.py`.

## Sumber Data dan Lisensi
- PV Module Operating Temperature (Driesse, Theristis, Stein, 2023),
  DOI: 10.21948/2204673. Periksa lisensi pada halaman dataset sebelum dipakai.
- Open-Meteo (ERA5): iradiasi, suhu udara, dan angin per jam, CC BY 4.0.
- Opsional: PVDAQ (NREL), CC BY 4.0, DOI 10.25984/1846021.

## Lisensi Kode
MIT (lihat berkas LICENSE).
