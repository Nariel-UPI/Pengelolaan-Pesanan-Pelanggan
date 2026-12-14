import data_pesanan
import modul_tampil


def hitung_rincian(jumlah, harga_satuan):
    """
    Algoritma inti perhitungan tagihan:
    1. Subtotal = jumlah * harga_satuan
    2. Tangga diskon bertingkat tanpa celah batas (0%, 5%, 10%, 15%)
    3. Pengurangan diskon sebelum PPN 11%
    Mengembalikan tuple: (subtotal, persen_diskon, nominal_diskon, setelah_diskon, ppn, total_tagihan)
    """
    subtotal = jumlah * harga_satuan

    # Tangga percabangan if/elif/else berurutan untuk menjaga titik batas kritis
    if subtotal < 1000000:
        persen_diskon = 0.0
    elif subtotal <= 5000000:
        persen_diskon = 0.05
    elif subtotal <= 10000000:
        persen_diskon = 0.10
    else:
        persen_diskon = 0.15

    nominal_diskon = subtotal * persen_diskon
    setelah_diskon = subtotal - nominal_diskon
    ppn = setelah_diskon * 0.11
    total_tagihan = setelah_diskon + ppn

    return subtotal, persen_diskon, nominal_diskon, setelah_diskon, ppn, total_tagihan


def hitung_satu_pesanan():
    """Menu 3: Menampilkan struk rincian tagihan untuk 1 pelanggan terpilih."""
    modul_tampil.tampilkan_semua()

    if len(data_pesanan.pelanggan) == 0:
        return

    while True:
        try:
            nomor = int(input("Pilih nomor pesanan yang akan dihitung (0 untuk batal): "))
            if nomor == 0:
                print("Perhitungan dibatalkan.")
                return
            if 1 <= nomor <= len(data_pesanan.pelanggan):
                break
            print(f"[!] Nomor tidak valid. Pilih antara 1 sampai {len(data_pesanan.pelanggan)}.")
        except ValueError:
            print("[!] Input harus berupa angka.")

    indeks = nomor - 1
    nama = data_pesanan.pelanggan[indeks]
    jumlah = data_pesanan.pesanan[indeks][0]
    harga = data_pesanan.pesanan[indeks][1]

    subtotal, persen_diskon, nominal_diskon, setelah_diskon, ppn, total_tagihan = hitung_rincian(
        jumlah, harga
    )

    print("\n" + "=" * 50)
    print("STRUK TAGIHAN PESANAN".center(50))
    print("=" * 50)
    print(f"Nama Pelanggan   : {nama}")
    print(f"Jumlah x Harga   : {jumlah} x {modul_tampil.format_rupiah(harga)}")
    print("-" * 50)
    print(f"Subtotal Awal    : {modul_tampil.format_rupiah(subtotal):>28}")
    print(f"Diskon ({int(persen_diskon * 100):>2}%)     : {modul_tampil.format_rupiah(nominal_diskon):>28}")
    print(f"Setelah Diskon   : {modul_tampil.format_rupiah(setelah_diskon):>28}")
    print(f"PPN (11%)        : {modul_tampil.format_rupiah(ppn):>28}")
    print("=" * 50)
    print(f"TOTAL TAGIHAN    : {modul_tampil.format_rupiah(total_tagihan):>28}")
    print("=" * 50)