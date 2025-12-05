"""
Modul Inti Studi Hobi
Berisi fungsi-fungsi logika utama: rekomendasi, estimasi, pembuatan rencana,
pencatatan sesi, ringkasan, serta fungsi load/save untuk persistence sederhana.
"""

import json
import os
from datetime import datetime, timedelta
from studi_hobi_catalog import HOBI_KATALOG, DEFAULT_LOG_FILE

# Penyimpanan sesi (in-memory). Gunakan load_log/save_log untuk persistensi.
SESI_LOG = []

def rekomendasi_hobi(min_waktu_mingguan=2, tipe_preferensi=None):
    """
    Memberi rekomendasi hobi berdasarkan ketersediaan waktu mingguan dan tipe preferensi.

    Args:
        min_waktu_mingguan (int/float): Jam per minggu yang bisa disediakan pengguna.
        tipe_preferensi (str|None): Filter menurut jenis hobi (mis. 'kreatif', 'olahraga', 'teknis', 'intelektual').

    Returns:
        list: Daftar nama hobi yang direkomendasikan.
    """
    rekomendasi = []
    for hobi, meta in HOBI_KATALOG.items():
        # Heuristik sederhana: jika pengguna menyediakan jam per minggu yang
        # cukup untuk menyelesaikan total_jam/20 per minggu => cocok
        threshold = max(1, meta["perkiraan_jam_untuk_awal"] / 20)
        if min_waktu_mingguan >= 0 and min_waktu_mingguan >= threshold:
            if tipe_preferensi:
                if tipe_preferensi.lower() in meta["jenis"]:
                    rekomendasi.append(hobi)
            else:
                rekomendasi.append(hobi)
    return rekomendasi

def daftar_perlengkapan(hobi):
    """
    Mengembalikan daftar perlengkapan dasar untuk sebuah hobi jika ada dalam katalog.

    Args:
        hobi (str): Nama hobi.

    Returns:
        list|None: Daftar perlengkapan atau None jika hobi tidak ditemukan.
    """
    key = hobi.lower()
    meta = HOBI_KATALOG.get(key)
    if not meta:
        return None
    return meta["perlengkapan"]

def estimasi_waktu_belajar(hobi, jam_per_minggu):
    """
    Estimasi lama (dalam minggu) untuk mencapai dasar suatu hobi berdasarkan jam per minggu.

    Args:
        hobi (str): Nama hobi.
        jam_per_minggu (int/float): Jam yang dialokasikan per minggu.

    Returns:
        dict|None: {'hobi', 'perkiraan_minggu', 'perkiraan_selesai'} atau None jika hobi tidak ditemukan.
    """
    key = hobi.lower()
    meta = HOBI_KATALOG.get(key)
    if not meta:
        return None
    if jam_per_minggu <= 0:
        raise ValueError("Jam per minggu harus lebih dari 0.")
    total_jam = meta["perkiraan_jam_untuk_awal"]
    minggu = int((total_jam + jam_per_minggu - 1) // jam_per_minggu)  # pembulatan ke atas
    tanggal_selesai = (datetime.now().date() + timedelta(weeks=minggu)).isoformat()
    return {"hobi": hobi, "perkiraan_minggu": minggu, "perkiraan_selesai": tanggal_selesai}

def buat_rencana_latihan(hobi, minggu, jam_per_minggu):
    """
    Membuat rencana latihan sederhana membagi jam belajar tiap minggu ke sesi harian (heuristik).

    Args:
        hobi (str): Nama hobi.
        minggu (int): Lama rencana dalam minggu.
        jam_per_minggu (float): Jam per minggu.

    Returns:
        dict: Rencana berisi daftar minggu dengan jam per minggu dan rekomendasi sesi.
    """
    if minggu <= 0 or jam_per_minggu <= 0:
        raise ValueError("Minggu dan jam_per_minggu harus lebih dari 0.")
    rencana = {"hobi": hobi, "total_minggu": minggu, "minggu": []}
    for m in range(1, minggu + 1):
        faktor = 1.1 if m == 1 else 1.0
        jam_minggu_ini = round(jam_per_minggu * faktor, 2)
        sesi = []
        # Saran standar: 3 sesi per minggu jika cukup jam, jika sedikit pakai 1 sesi
        sesi_count = 3 if jam_minggu_ini >= 3 else 1
        jam_per_sesi = round(jam_minggu_ini / sesi_count, 2)
        for s in range(sesi_count):
            sesi.append({"sesi_ke": s+1, "durasi_jam": jam_per_sesi})
        rencana["minggu"].append({"minggu_ke": m, "jam_minggu": jam_minggu_ini, "sesi": sesi})
    return rencana

def catat_sesi(hobi, durasi_jam, catatan="", autosave=False, filepath=DEFAULT_LOG_FILE):
    """
    Mencatat sesi belajar/praktik hobi ke SESI_LOG (in-memory) dan opsional menyimpan ke file.

    Args:
        hobi (str): Nama hobi.
        durasi_jam (float): Durasi sesi dalam jam (boleh desimal).
        catatan (str): Catatan singkat terkait sesi.
        autosave (bool): Jika True, panggil save_log setelah mencatat.
        filepath (str): Lokasi file untuk autosave jika diaktifkan.

    Returns:
        dict: Entri sesi yang disimpan.
    """
    if durasi_jam <= 0:
        raise ValueError("Durasi harus lebih dari 0 jam.")
    entry = {
        "hobi": hobi,
        "durasi_jam": float(durasi_jam),
        "catatan": catatan,
        "waktu": datetime.now().isoformat()
    }
    SESI_LOG.append(entry)
    if autosave:
        save_log(filepath)
    return entry

def ringkasan_log(hobi=None):
    """
    Memberikan ringkasan total jam yang dicatat dan jumlah sesi.

    Args:
        hobi (str|None): Jika diberikan, ringkasan difilter untuk hobi tersebut.

    Returns:
        dict: {'total_jam': float, 'jumlah_sesi': int, 'per_hobi': {hobi: {...}}}
    """
    filtered = [e for e in SESI_LOG if (hobi is None or e["hobi"].lower() == hobi.lower())]
    total = sum(e["durasi_jam"] for e in filtered)
    per_hobi = {}
    for e in filtered:
        key = e["hobi"].lower()
        if key not in per_hobi:
            per_hobi[key] = {"total_jam": 0.0, "jumlah_sesi": 0}
        per_hobi[key]["total_jam"] += e["durasi_jam"]
        per_hobi[key]["jumlah_sesi"] += 1
    # Round untuk tampilan
    for k in per_hobi:
        per_hobi[k]["total_jam"] = round(per_hobi[k]["total_jam"], 2)
    return {"total_jam": round(total, 2), "jumlah_sesi": len(filtered), "per_hobi": per_hobi}

def save_log(filepath=DEFAULT_LOG_FILE):
    """
    Menyimpan SESI_LOG ke file JSON.

    Args:
        filepath (str): Path file output.
    """
    try:
        with open(filepath, "w", encoding="utf-8") as f:
            json.dump(SESI_LOG, f, ensure_ascii=False, indent=2)
    except Exception as e:
        raise IOError(f"Gagal menyimpan log ke {filepath}: {e}")

def load_log(filepath=DEFAULT_LOG_FILE):
    """
    Memuat log sesi dari file JSON ke SESI_LOG (mengganti isi saat ini).

    Args:
        filepath (str): Path file input.

    Returns:
        int: Jumlah entri yang dimuat.
    """
    global SESI_LOG
    if not os.path.exists(filepath):
        SESI_LOG = []
        return 0
    try:
        with open(filepath, "r", encoding="utf-8") as f:
            SESI_LOG = json.load(f)
        return len(SESI_LOG)
    except Exception as e:
        raise IOError(f"Gagal memuat log dari {filepath}: {e}")

def contoh_penggunaan():
    """Fungsi demo singkat yang mengembalikan beberapa contoh keluaran (tidak interaktif)."""
    contoh = {}
    contoh["rekomendasi"] = rekomendasi_hobi(min_waktu_mingguan=3)
    contoh["perlengkapan_melukis"] = daftar_perlengkapan("melukis")
    contoh["estimasi_memasak"] = estimasi_waktu_belajar("memasak", 5)
    contoh["rencana_coding_4mgg"] = buat_rencana_latihan("coding", 4, 4)
    return contoh

# Jika modul ini dijalankan sendiri, tampilkan ringkasan contoh sederhana
if __name__ == "__main__":
    print("Contoh keluaran modul studi hobi (core):")
    print(contoh_penggunaan())