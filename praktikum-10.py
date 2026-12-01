"""Sistem Inventaris Toko Elektronik "Maju Jaya" (CLI)."""

# ===== STRUKTUR DATA =====
# Tuple: kategori bersifat statis (tidak boleh berubah)
KATEGORI_BARANG = ("Laptop", "Smartphone", "Aksesoris", "Komponen")

# List of Dictionaries: database barang
daftar_barang = []

# Set: menyimpan ID unik yang sudah terdaftar
set_id_terdaftar = set()


# ===== FUNGSI BANTUAN =====
def input_teks(pesan):
    """Meminta teks sampai tidak kosong."""
    while True:
        teks = input(pesan).strip()
        if teks:
            return teks
        print("Error: Input tidak boleh kosong.")


def input_angka(pesan):
    """Meminta bilangan bulat >= 0 sampai valid."""
    while True:
        try:
            angka = int(input(pesan))
        except ValueError:
            print("Error: Masukkan angka bulat (tanpa huruf, titik, atau koma).")
            continue

        if angka < 0:
            print("Error: Angka tidak boleh negatif.")
            continue
        return angka


def pilih_kategori():
    """Meminta pengguna memilih kategori dari tuple KATEGORI_BARANG."""
    print("Pilih kategori:")
    for nomor, kategori in enumerate(KATEGORI_BARANG, start=1):
        print(f"  {nomor}. {kategori}")

    while True:
        nomor = input_angka("Nomor kategori: ")
        if 1 <= nomor <= len(KATEGORI_BARANG):
            return KATEGORI_BARANG[nomor - 1]
        print(f"Error: Pilih angka 1 sampai {len(KATEGORI_BARANG)}.")


# ===== FITUR 1: TAMBAH BARANG (CREATE) =====
def tambah_barang():
    print("\n--- TAMBAH BARANG ---")
    # upper() agar "elk-01" dan "ELK-01" dianggap sama
    id_barang = input_teks("ID Barang   : ").upper()

    if id_barang in set_id_terdaftar:
        print(f"Error: ID {id_barang} sudah terdaftar. Barang ditolak.")
        return

    nama = input_teks("Nama Barang : ")
    harga = input_angka("Harga (Rp)  : ")
    stok = input_angka("Stok        : ")
    kategori = pilih_kategori()

    daftar_barang.append({
        "id_barang": id_barang,
        "nama": nama,
        "harga": harga,
        "stok": stok,
        "kategori": kategori,
    })
    set_id_terdaftar.add(id_barang)
    print(f"Sukses: {nama} berhasil ditambahkan.")


# ===== FITUR 2: LIHAT SEMUA BARANG (READ) =====
def lihat_barang():
    print("\n--- DAFTAR BARANG ---")
    if not daftar_barang:
        print("Belum ada barang.")
        return

    header = (f"{'ID':<10} {'Nama':<25} {'Kategori':<12} "
              f"{'Harga (Rp)':>15} {'Stok':>6}  Keterangan")
    garis = "-" * len(header)

    print(garis)
    print(header)
    print(garis)
    for barang in daftar_barang:
        keterangan = "Stok Menipis" if barang["stok"] < 3 else "-"
        # .25 memotong nama yang terlalu panjang agar tabel tetap rapi
        print(f"{barang['id_barang']:<10} {barang['nama']:<25.25} "
              f"{barang['kategori']:<12} {barang['harga']:>15,} "
              f"{barang['stok']:>6}  {keterangan}")
    print(garis)


# ===== FITUR 3: HAPUS BARANG (DELETE) =====
def cari_barang(id_barang):
    """Mengembalikan dictionary barang, atau None jika tidak ada."""
    for barang in daftar_barang:
        if barang.get("id_barang") == id_barang:
            return barang
    return None


def hapus_barang():
    print("\n--- HAPUS BARANG ---")
    id_barang = input_teks("ID Barang yang dihapus: ").upper()
    barang = cari_barang(id_barang)

    if barang is None:
        print("Barang tidak ditemukan")
        return

    daftar_barang.remove(barang)
    set_id_terdaftar.discard(id_barang)
    print(f"Sukses: {barang['nama']} ({id_barang}) berhasil dihapus.")


# ===== MENU UTAMA =====
def tampilkan_menu():
    print("\n===== INVENTARIS TOKO MAJU JAYA =====")
    print("1. Tambah Barang")
    print("2. Lihat Semua Barang")
    print("3. Hapus Barang")
    print("4. Keluar")


def keluar():
    print("Terima kasih telah menggunakan sistem Maju Jaya. Sampai jumpa!")


def main():
    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-4): ").strip()

        if pilihan == "1":
            tambah_barang()
        elif pilihan == "2":
            lihat_barang()
        elif pilihan == "3":
            hapus_barang()
        elif pilihan == "4":
            keluar()
            break
        else:
            print("Error: Pilihan tidak valid.")


if __name__ == "__main__":
    main()
    