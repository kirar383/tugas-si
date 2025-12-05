"""
Modul Katalog Hobi
Menampung data katalog hobi dan konfigurasi default untuk modul studi hobi.
"""

# Katalog contoh: setiap entri berisi metadata dasar
HOBI_KATALOG = {
    "melukis": {
        "jenis": "kreatif",
        "perkiraan_jam_untuk_awal": 40,
        "perlengkapan": ["cat akrilik", "kuas set", "kanvas", "palet", "lap kain"]
    },
    "fotografi": {
        "jenis": "kreatif/teknis",
        "perkiraan_jam_untuk_awal": 60,
        "perlengkapan": ["kamera (DSLR/mirrorless/HP)", "lensa (opsional)", "tripod", "kartu memori"]
    },
    "memasak": {
        "jenis": "keterampilan praktis",
        "perkiraan_jam_untuk_awal": 30,
        "perlengkapan": ["kompor", "panci/wajan", "pisau dapur", "talenan"]
    },
    "berenang": {
        "jenis": "olahraga",
        "perkiraan_jam_untuk_awal": 50,
        "perlengkapan": ["baju renang", "kacamata renang", "topi renang"]
    },
    "belajar bahasa": {
        "jenis": "intelektual",
        "perkiraan_jam_untuk_awal": 200,
        "perlengkapan": ["buku/kurikulum", "aplikasi belajar", "kamus"]
    },
    "coding": {
        "jenis": "teknis",
        "perkiraan_jam_untuk_awal": 150,
        "perlengkapan": ["komputer", "editor teks/IDE", "koneksi internet (opsional)"]
    }
}

# Nama file default untuk menyimpan log sesi (bisa diubah saat dipanggil)
DEFAULT_LOG_FILE = "hobi_log.json"