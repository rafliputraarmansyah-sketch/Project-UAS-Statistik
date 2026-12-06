# UAS Statistik (PIF251314) - Kelompok 2
## Topik 08: Benchmarking Algoritma Pathfinding (Dijkstra vs. A*)

Repositori ini memuat kode sumber eksperimen *benchmarking* algoritma *pathfinding* pada grid 2D 100x100. Repositori ini dibuat untuk memenuhi tugas akhir mata kuliah Statistik pada Program Studi Teknik Informatika UIN Suska Riau.

### Anggota Kelompok 2:
1. Rafli Putra Armansyah (12550111114) - System & Benchmarking Engineer
2. Fitri Khairani Sitorus ( ) - Data Analyst
3. Ahmad Farhan Rantisi (12550111050) - Statistician

### Spesifikasi Pengujian Eksperimen
Eksperimen dijalankan secara spesifik pada lingkungan komputasi berikut:
- **Sistem Operasi:** Windows 11 Home Single Language 64-bit (Build 26300)
- **Model Perangkat:** MSI Thin 15 B12UCX
- **Prosesor:** 12th Gen Intel(R) Core(TM) i7-12650H (16 CPUs, ~2.3GHz)
- **Memori:** 24 GB RAM, 512 GB ROM
- **GPU Terintegrasi:** Intel(R) UHD Graphics
- **GPU Diskrit:** NVIDIA GeForce RTX 3050 Laptop GPU
- **Versi Python:** 3.14.0

### Struktur Repositori:
- `benchmark_pathfinding.py`: Skrip inti pembuat dataset. Dilengkapi dengan kontrol memori O(1), intervensi *Garbage Collector* (`gc.disable()`), dan penguncian *Random Seed* untuk memastikan hasil metrik bebas *noise* dan dapat direplikasi (*reproducible*).
- `dataset_pathfinding.csv`: Hasil eksekusi berulang sebanyak 30 iterasi independen (n=30) yang disetorkan untuk analisis statistik tingkat lanjut.

### Panduan Eksekusi (How to Run):
1. Pastikan Python 3 sudah terinstal di sistem Anda.
2. Lakukan *clone* pada repositori ini.
3. Buka terminal atau Command Prompt pada direktori repositori.
4. Jalankan perintah: `python benchmark_pathfinding.py`
5. Data metrik waktu dan *nodes* akan langsung dicetak pada terminal dan diekspor ke `dataset_pathfinding.csv`.