# Rumusan Masalah dan Nilai Tambah

## Latar Belakang
Efisiensi modul PV turun ketika suhu sel naik. Di iklim tropis seperti
Indonesia, suhu udara dan iradiasi yang tinggi membuat rugi akibat suhu
cukup besar. Akurasi model suhu modul menentukan akurasi estimasi energi.
Model steady-state (NOCT/Faiman) sederhana, tetapi tidak menangkap respons
termal modul yang berubah terhadap waktu, sedangkan model ODE dinamis dapat.

## Rumusan Masalah
1. Model suhu mana (NOCT, Faiman, atau ODE dinamis) yang paling akurat
   terhadap data suhu modul terukur?
2. Berapa besar rugi energi akibat suhu di beberapa lokasi di Indonesia
   bila memakai model yang terkalibrasi?

## Tujuan
- Mengkalibrasi parameter tiap model dengan least_squares pada data terukur.
- Membandingkan galat model dengan RMSE dan MAE.
- Menghitung rugi energi akibat suhu di 3 sampai 5 lokasi di Indonesia.

## Nilai Tambah
- Kalibrasi pada data terukur terbuka, bukan hanya parameter bawaan.
- Perbandingan model dinamis dengan model steady-state.
- Penerapan pada data iklim tropis Indonesia dari ERA5.

## Data dan Metode Singkat
- Data: PV Module Operating Temperature (DOI 10.21948/2204673) dan
  Open-Meteo ERA5 untuk 3 sampai 5 lokasi di Indonesia.
- Metode: model steady-state (NOCT/Faiman) dan ODE orde-1 (RK4 atau
  solve_ivp), kalibrasi dengan least_squares, evaluasi RMSE dan MAE.

## Keterbatasan
- Data terukur berasal dari satu lokasi dan satu tahun.
- ERA5 adalah data reanalisis, bukan pengukuran langsung di lokasi.
- Hasil di Indonesia adalah estimasi dan belum divalidasi lokal.
