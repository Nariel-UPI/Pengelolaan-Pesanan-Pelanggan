import modul_tampil
import modul_entri
import modul_kalkulasi
import modul_ubah_rekap


def menu_utama():
    """Menampilkan menu utama sistem PESAN dalam perulangan while True."""
    while True:
        print("\n" + "=" * 50)
        print("SISTEM PESAN - PENGELOLAAN PESANAN PELANGGAN".center(50))
        print("=" * 50)
        print("1. Tampilkan seluruh pesanan")
        print("2. Tambah pesanan")
        print("3. Hitung tagihan satu pesanan")
        print("4. Ubah jumlah pesanan")
        print("5. Rekapitulasi omzet dan diskon")
        print("6. Keluar")
        print("=" * 50)

        pilihan = input("Pilih menu (1-6): ").strip()

        if pilihan == "1":
            modul_tampil.tampilkan_semua()
        elif pilihan == "2":
            modul_entri.tambah_pesanan()
        elif pilihan == "3":
            modul_kalkulasi.hitung_satu_pesanan()
        elif pilihan == "4":
            modul_ubah_rekap.ubah_jumlah()
        elif pilihan == "5":
            modul_ubah_rekap.rekapitulasi_omzet()
        elif pilihan == "6":
            print("\nTerima kasih telah menggunakan sistem PESAN. Program ditutup.")
            break
        else:
            print("\n[!] Pilihan tidak valid. Silakan masukkan angka 1 sampai 6.")


if __name__ == "__main__":
    menu_utama()
    