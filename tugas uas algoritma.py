import csv
import os
from datetime import datetime


# =============================
# LOGIN
# =============================
def login():
    print("LOGIN TOKO ELEKTRONIK")
    username = input("Username: ")
    password = input("Password: ")

    if username == "admin" and password == "123":
        print("Login berhasil\n")
        menu()
    else:
        print("Login gagal\n")
        login()


# =============================
# LOAD & SAVE BARANG
# =============================
def load_barang():
    barang = {}
    try:
        with open("barang.txt", "r") as file:
            for line in file:
                parts = line.strip().split("|")
                if len(parts) == 5:
                    kode, nama, kategori, harga, stok = parts
                    barang[kode] = {
                        "nama": nama,
                        "kategori": kategori,
                        "harga": int(harga),
                        "stok": int(stok)
                    }
    except FileNotFoundError:
        pass
    return barang



def save_barang(barang):
    with open("barang.txt", "w") as file:
        for kode, data in barang.items():
            kategori = data.get('kategori', 'Umum')
            file.write(f"{kode}|{data['nama']}|{kategori}|{data['harga']}|{data['stok']}\n")


# =============================
# TAMBAH BARANG
# =============================
def tambah_barang(barang):
    kode = input("Kode Barang: ")
    nama = input("Nama Barang: ")
    kategori = input("Kategori: ")
    harga = int(input("Harga: "))
    stok = int(input("Stok: "))

    barang[kode] = {
        "nama": nama,
        "kategori": kategori,
        "harga": harga,
        "stok": stok
    }

    with open("barang.txt", "a") as file:
        file.write(f"{kode}|{nama}|{kategori}|{harga}|{stok}\n")

    save_barang(barang)
    print("Barang berhasil ditambahkan")


# =============================
# TRANSAKSI
# =============================
def transaksi(barang):
    kode = input("Kode Barang: ")

    if kode not in barang:
        print("Barang tidak ditemukan")
        return

    jumlah = int(input("Jumlah beli: "))

    if jumlah > barang[kode]["stok"]:
        print("Stok tidak cukup")
        return

    subtotal = barang[kode]["harga"] * jumlah

    # Diskon
    if subtotal >= 5000000:
        diskon = subtotal * 0.1
    else:
        diskon = 0

    total = subtotal - diskon
    barang[kode]["stok"] -= jumlah
    save_barang(barang)

    # Simpan ke CSV
    with open("laporan_transaksi.csv", "a", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            datetime.now().strftime("%Y-%m-%d %H:%M"),
            kode,
            barang[kode]["nama"],
            jumlah,
            total
        ])

    

    print("\n--- STRUK PEMBELIAN ---")
    print("Nama Barang :", barang[kode]["nama"])
    print("Jumlah      :", jumlah)
    print("Subtotal    :", subtotal)
    print("Diskon      :", diskon)
    print("Total Bayar :", total)


# =============================
# LAPORAN
# =============================
def laporan():
    print("\nLAPORAN PENJUALAN")
    total_transaksi = 0
    total_pendapatan = 0

    try:
        with open("laporan_transaksi.csv", "r") as file:
            reader = csv.reader(file)
            for row in reader:
                if len(row) >= 5:
                    try:
                        total_transaksi += 1
                        total_pendapatan += int(row[4])
                    except ValueError:
                        pass  # Skip invalid rows

        print("Jumlah Transaksi :", total_transaksi)
        print("Total Pendapatan :", total_pendapatan)
        print("Laporan tersimpan di laporan_transaksi.csv (Excel)")
    except FileNotFoundError:
        print("Belum ada transaksi")


# =============================
# MENU UTAMA
# =============================
def menu():
    barang = load_barang()

    while True:
        print("\nTOKO ELEKTRONIK")
        print("1. Lihat Barang")
        print("2. Tambah Barang")
        print("3. Transaksi")
        print("4. Laporan")
        print("5. Exit")

        pilih = input("Pilih menu: ")

        if pilih == "1":
            for kode, data in barang.items():
                print(kode, data["nama"], data["harga"], "Stok:", data["stok"])
        elif pilih == "2":
            tambah_barang(barang)
        elif pilih == "3":
            transaksi(barang)
        elif pilih == "4":
            laporan()
        else:
            print("Terima kasih")
            break


# =============================
# PROGRAM START
# =============================
login()
