# Studi Hobi — Sistem Rekomendasi, Rencana & Pencatatan Sesi

Proyek ini adalah modul Python sederhana untuk membantu pengguna:
- mendapatkan rekomendasi hobi berdasarkan ketersediaan waktu dan preferensi,
- melihat perlengkapan yang diperlukan,
- memperkirakan waktu belajar dasar,
- membuat rencana latihan mingguan,
- serta mencatat dan merangkum sesi belajar/praktik hobi.

Implementasi dibagi menjadi modul terpisah untuk memisahkan model data/katalog, logika inti, dan antarmuka CLI.

## Fitur Utama
- Rekomendasi hobi berdasarkan jam per minggu dan jenis preferensi (kreatif, olahraga, teknis, intelektual)
- Daftar perlengkapan dasar untuk setiap hobi pada katalog
- Estimasi lama (minggu) untuk mencapai level dasar berdasarkan jam per minggu
- Pembuatan rencana latihan per minggu yang memecah jam menjadi sesi harian/ mingguan
- Pencatatan sesi (durasi, catatan, timestamp) yang tersimpan di memori dan dapat disimpan ke file JSON
- Ringkasan log: total jam, jumlah sesi, dan per-hobi
- Fungsi load/save untuk persistensi sederhana (file JSON)

## Struktur Proyek
- studi_hobi_catalog.py
  - Menyimpan katalog hobi (HOBI_KATALOG) dan konfigurasi default (DEFAULT_LOG_FILE).
- studi_hobi_core.py
  - Logika inti: rekomendasi_hobi, daftar_perlengkapan, estimasi_waktu_belajar, buat_rencana_latihan, catat_sesi, ringkasan_log, save_log, load_log, contoh_penggunaan.
  - Menyimpan sesi sementara di variabel SESI_LOG dan menyediakan kemampuan menyimpan/memuat ke file JSON.
- main.py
  - Antarmuka CLI interaktif yang memanfaatkan fungsi-fungsi dari studi_hobi_core.
  - Menu untuk rekomendasi, estimasi, pembuatan rencana, pencatatan sesi, ringkasan, dan penyimpanan log.

## Penjelasan Katalog (studi_hobi_catalog.py)
- HOBI_KATALOG: Dictionary yang berisi entri hobi; setiap entri memiliki:
  - jenis: kategori/tipe hobi (mis. "kreatif", "olahraga", "teknis", "intelektual")
  - perkiraan_jam_untuk_awal: estimasi jam yang dibutuhkan untuk mencapai dasar
  - perlengkapan: daftar perlengkapan awal yang direkomendasikan
- DEFAULT_LOG_FILE: Nama file default tempat penyimpanan log sesi (mis. "hobi_log.json").

Anda dapat menambah/mengubah entri katalog untuk menyesuaikan daftar hobi.

## Deskripsi Fungsi Utama (studi_hobi_core.py)
- rekomendasi_hobi(min_waktu_mingguan=2, tipe_preferensi=None)
  - Mengembalikan daftar hobi yang cocok berdasarkan jam per minggu dan (opsional) tipe preferensi.
  - Heuristik sederhana menggunakan `perkiraan_jam_untuk_awal / 20` sebagai threshold minimal per minggu.

- daftar_perlengkapan(hobi)
  - Mengembalikan daftar perlengkapan dasar jika hobi ada pada katalog.

- estimasi_waktu_belajar(hobi, jam_per_minggu)
  - Mengembalikan estimasi jumlah minggu hingga mencapai dasar dan tanggal perkiraan selesai.
  - Validasi: jam_per_minggu harus > 0.

- buat_rencana_latihan(hobi, minggu, jam_per_minggu)
  - Membuat rencana mingguan dengan pembagian sesi (heuristik: 3 sesi/minggu jika jam mencukupi, lainnya 1 sesi).
  - Menambahkan sedikit peningkatan waktu pada minggu pertama (faktor adaptasi).

- catat_sesi(hobi, durasi_jam, catatan="", autosave=False, filepath=DEFAULT_LOG_FILE)
  - Menyimpan entri sesi ke list SESI_LOG (in-memory) dan opsional menyimpan ke file JSON saat autosave True.
  - Validasi: durasi_jam > 0.

- ringkasan_log(hobi=None)
  - Menghasilkan ringkasan total jam, jumlah sesi, dan ringkasan per hobi.
  - Jika `hobi` diberikan, ringkasan difilter untuk hobi tersebut.

- save_log(filepath=DEFAULT_LOG_FILE)
  - Menyimpan SESI_LOG ke file JSON.

- load_log(filepath=DEFAULT_LOG_FILE)
  - Memuat file JSON ke SESI_LOG, menggantikan isi memori saat ini.

- contoh_penggunaan()
  - Mengembalikan contoh keluaran fungsi-fungsi core untuk demo non-interaktif.

## Cara Menjalankan (CLI)
1. Pastikan Python 3.x terinstal.
2. Simpan file berikut di folder yang sama:
   - studi_hobi_catalog.py
   - studi_hobi_core.py
   - main.py
3. Jalankan:
   ```bash
   python main.py
   ```
4. Ikuti menu teks untuk:
   - mendapatkan rekomendasi hobi,
   - melihat perlengkapan,
   - membuat rencana,
   - mencatat sesi,
   - melihat ringkasan,
   - menyimpan/memuat log.

## Contoh Alur Penggunaan
- Mendapatkan rekomendasi:
  - Input: jam per minggu = 3, tipe preferensi = "kreatif"
  - Output: daftar hobi kreatif yang cocok berdasarkan katalog

- Estimasi waktu:
  - Input: hobi = "memasak", jam_per_minggu = 5
  - Output: estimasi minggu sampai dasar dan tanggal target penyelesaian

- Mencatat sesi:
  - Input: hobi="coding", durasi_jam=1.5, catatan="Latihan algoritma"
  - Hasil: entri ditambahkan ke log dan (opsional) disimpan ke file JSON

- Ringkasan:
  - Output: total jam yang dicatat, jumlah sesi, dan per-hobi ringkasan

## Format Penyimpanan
- File penyimpanan default: `hobi_log.json` (nilai bisa diubah dengan mengirimkan argumen filepath).
- Format: JSON array berisi objek dengan keys:
  - hobi, durasi_jam, catatan, waktu

Contoh isi file:
```json
[
  {
    "hobi": "coding",
    "durasi_jam": 1.5,
    "catatan": "Belajar sorting",
    "waktu": "2025-12-04T08:30:00.123456"
  }
]
```

## Konfigurasi & Penyesuaian
- Ubah katalog hobi di `studi_hobi_catalog.py` untuk menambah atau memodifikasi hobi dan metadatanya.
- Ganti `DEFAULT_LOG_FILE` jika ingin file log dengan nama/location lain.
- Sesuaikan heuristik:
  - Pembagian sesi dan faktor adaptasi di `buat_rencana_latihan`
  - Threshold rekomendasi di `rekomendasi_hobi`

## Pengembangan & Ekstensi yang Direkomendasikan
- Persistensi yang lebih baik:
  - Gunakan SQLite/Postgres untuk menyimpan sesi, metadata pengguna, dan riwayat rencana.
- Multi-user:
  - Tambahkan konsep user/account untuk melacak log per pengguna.
- GUI / Web:
  - Bangun antarmuka web (Flask/FastAPI + frontend) atau aplikasi desktop/mobile.
- Notifikasi & Pengingat:
  - Integrasi pengingat harian/mingguan untuk mendorong konsistensi latihan.
- Analytics:
  - Visualisasi jam belajar per periode, tren kemajuan, heatmap sesi.
- Unit tests:
  - Tambahkan tes untuk validasi alur utama: estimasi, pembuatan rencana, catat_sesi, load/save.
- Import/Export:
  - Ekspor log ke CSV/Excel atau impor dari format lain.

## Desain & Praktik Terbaik
- Separation of concerns: katalog terpisah (data), logika inti, dan antarmuka.
- Input validation: fungsi memvalidasi parameter penting (mis. durasi > 0, jam_per_minggu > 0).
- Snapshot untuk laporan: ketika memproduksi ringkasan, data diambil dari SESI_LOG tanpa memodifikasi entri.
- Simplicity-first: heuristik dan aturan mudah dibaca dan diubah sesuai kebutuhan pengguna.

---

Terima kasih telah menggunakan modul "Studi Hobi". Jika Anda ingin:
- menambahkan persistensi database,
- membuat API atau UI,
- menambah fitur multi-user atau integrasi kalender,