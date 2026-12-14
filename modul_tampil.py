import data_pesanan


def format_rupiah(angka):
    """Mengubah angka menjadi format mata uang Rupiah (contoh: Rp 3.400.000)."""
    return "Rp " + f"{angka:,.0f}".replace(",", ".")


def tampilkan_semua():
    """Menu 1: Menampilkan seluruh daftar pesanan beserta subtotal awal."""
    print("\n" + "=" * 75)
    print("DAFTAR SELURUH PESANAN PELANGGAN".center(75))
    print("=" * 75)

    if len(data_pesanan.pelanggan) == 0:
        print("Belum ada data pesanan yang tersimpan.")
        print("=" * 75)
        return

    print(f"{'No':<4} | {'Nama Pelanggan':<20} | {'Jumlah':>7} | {'Harga Satuan':>15} | {'Subtotal':>17}")
    print("-" * 75)

    for i in range(len(data_pesanan.pelanggan)):
        nama = data_pesanan.pelanggan[i]
        jumlah = data_pesanan.pesanan[i][0]
        harga = data_pesanan.pesanan[i][1]
        subtotal = jumlah * harga

        print(
            f"{i + 1:<4} | {nama:<20} | {jumlah:>7} | "
            f"{format_rupiah(harga):>15} | {format_rupiah(subtotal):>17}"
        )

    print("=" * 75)
