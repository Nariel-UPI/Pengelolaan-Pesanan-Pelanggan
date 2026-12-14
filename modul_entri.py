import data_pesanan


def tambah_pesanan():
    """Menu 2: Menambahkan pesanan baru ke Parallel List dengan validasi input."""
    print("\n" + "=" * 50)
    print("TAMBAH PESANAN BARU".center(50))
    print("=" * 50)

    # Validasi nama pelanggan tidak boleh kosong
    while True:
        nama = input("Masukkan nama pelanggan : ").strip()
        if nama != "":
            break
        print("[!] Nama pelanggan tidak boleh kosong. Silakan ulangi.")

    # Validasi jumlah barang harus angka bulat > 0
    while True:
        try:
            jumlah = int(input("Masukkan jumlah barang  : "))
            if jumlah > 0:
                break
            print("[!] Jumlah barang harus lebih dari 0.")
        except ValueError:
            print("[!] Input tidak valid. Masukkan angka bulat positif.")

    # Validasi harga satuan harus angka > 0
    while True:
        try:
            harga_satuan = int(input("Masukkan harga satuan   : "))
            if harga_satuan > 0:
                break
            print("[!] Harga satuan harus lebih dari 0.")
        except ValueError:
            print("[!] Input tidak valid. Masukkan angka bulat positif.")

    # Sinkronisasi Parallel List: append ke kedua list secara bersamaan
    data_pesanan.pelanggan.append(nama)
    data_pesanan.pesanan.append([jumlah, harga_satuan])

    print("-" * 50)
    print(f"[OK] Pesanan atas nama '{nama}' berhasil ditambahkan!")
    print("=" * 50)