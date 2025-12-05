"""
Antarmuka CLI untuk Studi Hobi
Menggunakan fungsi dari studi_hobi_core dan menyimpan/ memuat log ke file.
"""

from studi_hobi_core import (
    rekomendasi_hobi, daftar_perlengkapan, estimasi_waktu_belajar,
    buat_rencana_latihan, catat_sesi, ringkasan_log, save_log, load_log
)
from studi_hobi_catalog import DEFAULT_LOG_FILE

def menu_interaktif(filepath=DEFAULT_LOG_FILE):
    """Antarmuka teks sederhana untuk user berinteraksi dengan modul studi hobi."""
    # Coba muat log lama (jika ada)
    try:
        jumlah = load_log(filepath)
        if jumlah:
            print(f"Muat {jumlah} entri sesi dari {filepath}.")
    except Exception as e:
        print("Peringatan: gagal memuat log:", e)

    print("=== STUDI HOBI INTERAKTIF ===")
    while True:
        print("\nPilih opsi:")
        print("1. Dapatkan rekomendasi hobi")
        print("2. Lihat daftar perlengkapan hobi")
        print("3. Estimasi waktu belajar hobi")
        print("4. Buat rencana latihan hobi")
        print("5. Catat sesi hobi")
        print("6. Lihat ringkasan log sesi")
        print("7. Contoh penggunaan (non-interaktif)")
        print("8. Simpan log sekarang")
        print("9. Keluar")
        try:
            pilihan = int(input("Masukkan pilihan (1-9): "))
        except ValueError:
            print("Input tidak valid. Masukkan angka 1-9.")
            continue

        if pilihan == 1:
            try:
                jam = float(input("Jam per minggu yang bisa Anda sediakan (mis. 3): "))
            except ValueError:
                print("Masukkan angka jam yang valid.")
                continue
            tipe = input("Tipe preferensi (opsional, mis. kreatif/olahraga/teknis/intelektual): ").strip() or None
            hasil = rekomendasi_hobi(jam, tipe)
            print("Rekomendasi hobi:", hasil if hasil else "Tidak ada rekomendasi berdasarkan parameter.")
        elif pilihan == 2:
            h = input("Masukkan nama hobi: ").strip()
            perl = daftar_perlengkapan(h)
            if perl is None:
                print("Hobi tidak ditemukan dalam katalog.")
            else:
                print(f"Perlengkapan untuk {h}: {perl}")
        elif pilihan == 3:
            h = input("Masukkan nama hobi: ").strip()
            try:
                jam = float(input("Jam per minggu: "))
                est = estimasi_waktu_belajar(h, jam)
                if est is None:
                    print("Hobi tidak ditemukan.")
                else:
                    print(f"Perkiraan selesai dasar untuk {h}: {est['perkiraan_minggu']} minggu (sampai {est['perkiraan_selesai']})")
            except ValueError as e:
                print("Error:", e)
        elif pilihan == 4:
            h = input("Masukkan nama hobi: ").strip()
            try:
                minggu = int(input("Berapa minggu rencana: "))
                jam = float(input("Jam per minggu: "))
                rencana = buat_rencana_latihan(h, minggu, jam)
                print("Rencana latihan dibuat:")
                for m in rencana["minggu"]:
                    print(f"Minggu {m['minggu_ke']}: {m['jam_minggu']} jam - Sesi: {m['sesi']}")
            except ValueError as e:
                print("Error:", e)
        elif pilihan == 5:
            h = input("Nama hobi: ").strip()
            try:
                dur = float(input("Durasi sesi (jam, mis. 1.5): "))
                note = input("Catatan (opsional): ").strip()
                ent = catat_sesi(h, dur, note, autosave=False)
                print("Sesi tercatat:", ent)
            except ValueError as e:
                print("Error:", e)
        elif pilihan == 6:
            h = input("Filter berdasarkan hobi (kosong = semua): ").strip() or None
            ring = ringkasan_log(h)
            print("Ringkasan:", ring)
        elif pilihan == 7:
            # Menggunakan contoh dari core (impor ulang kecil agar tidak mencampur namespace)
            from studi_hobi_core import contoh_penggunaan
            contoh = contoh_penggunaan()
            print("Contoh penggunaan:", contoh)
        elif pilihan == 8:
            try:
                save_log(filepath)
                print(f"Log disimpan ke {filepath}.")
            except Exception as e:
                print("Gagal menyimpan log:", e)
        elif pilihan == 9:
            # Simpan otomatis sebelum keluar
            try:
                save_log(filepath)
                print(f"Log tersimpan otomatis ke {filepath}. Keluar.")
            except Exception as e:
                print("Gagal menyimpan log saat keluar:", e)
            break
        else:
            print("Pilihan tidak valid. Coba lagi.")

if __name__ == "__main__":
    menu_interaktif()