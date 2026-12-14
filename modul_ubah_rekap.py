import data_pesanan
import modul_tampil
import modul_kalkulasi


def ubah_jumlah():
    """Menu 4: Mengubah jumlah barang pada Nested List pesanan[indeks][0]."""
    modul_tampil.tampilkan_semua()

    if len(data_pesanan.pelanggan) == 0:
        return

    while True:
        try:
            nomor = int(input("Pilih nomor pesanan yang ingin diubah (0 untuk batal): "))
            if nomor == 0:
                print("Perubahan dibatalkan.")
                return
            if 1 <= nomor <= len(data_pesanan.pelanggan):
                break
            print(f"[!] Nomor tidak valid. Pilih antara 1 sampai {len(data_pesanan.pelanggan)}.")
        except ValueError:
            print("[!] Input harus berupa angka.")

    indeks = nomor - 1
    nama = data_pesanan.pelanggan[indeks]
    jumlah_lama = data_pesanan.pesanan[indeks][0]

    print(f"\nPelanggan terpilih : {nama}")
    print(f"Jumlah saat ini    : {jumlah_lama}")

    while True:
        try:
            jumlah_baru = int(input("Masukkan jumlah baru (> 0): "))
            if jumlah_baru > 0:
                break
            print("[!] Jumlah barang harus lebih dari 0.")
        except ValueError:
            print("[!] Input tidak valid. Masukkan angka bulat positif.")

    # Manipulasi langsung elemen pertama pada Nested List
    data_pesanan.pesanan[indeks][0] = jumlah_baru

    print("-" * 50)
    print(f"[OK] Jumlah pesanan '{nama}' berhasil diubah dari {jumlah_lama} menjadi {jumlah_baru}.")
    print("=" * 50)


def rekapitulasi_omzet():
    """Menu 5: Mengakumulasi total omzet, total diskon, dan total PPN seluruh pesanan."""
    print("\n" + "=" * 60)
    print("REKAPITULASI OMZET DAN DISKON".center(60))
    print("=" * 60)

    jumlah_transaksi = len(data_pesanan.pelanggan)
    if jumlah_transaksi == 0:
        print("Belum ada transaksi untuk direkapitulasi.")
        print("=" * 60)
        return

    total_subtotal = 0
    total_diskon = 0
    total_omzet_bersih = 0
    total_ppn = 0
    total_tagihan_akhir = 0

    for i in range(jumlah_transaksi):
        jumlah = data_pesanan.pesanan[i][0]
        harga = data_pesanan.pesanan[i][1]

        subtotal, persen_diskon, nominal_diskon, setelah_diskon, ppn, total_tagihan = (
            modul_kalkulasi.hitung_rincian(jumlah, harga)
        )

        total_subtotal += subtotal
        total_diskon += nominal_diskon
        total_omzet_bersih += setelah_diskon
        total_ppn += ppn
        total_tagihan_akhir += total_tagihan

    print(f"Total Jumlah Transaksi              : {jumlah_transaksi:>19} pesanan")
    print("-" * 60)
    print(f"Total Subtotal Kotor                : {modul_tampil.format_rupiah(total_subtotal):>20}")
    print(f"Total Diskon Diberikan              : {modul_tampil.format_rupiah(total_diskon):>20}")
    print(f"Total Omzet Bersih (Setelah Diskon) : {modul_tampil.format_rupiah(total_omzet_bersih):>20}")
    print(f"Total PPN (11%)                     : {modul_tampil.format_rupiah(total_ppn):>20}")
    print("=" * 60)
    print(f"TOTAL TAGIHAN KESELURUHAN (+PPN)    : {modul_tampil.format_rupiah(total_tagihan_akhir):>20}")
    print("=" * 60)