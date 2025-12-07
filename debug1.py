# Data login
admin = {
    "admin": "1234",
    "kasir": "1234"
}

# Data makanan
makanan = [
    ("Bubur Lengkap", 23000),
    ("Soto Ayam", 15000),
    ("Soto Daging", 18000),
    ("Ketoprak", 16000)
]

# Data minuman
minuman = [
    ("Teh Tawar", 3000),
    ("Teh Manis", 5000),
    ("Es Jeruk", 8000),
    ("Air Putih Botol", 5000)
]

# Kode untuk login
def login():
    print("========== Kasir Burtong ==========")
    username = input("Masukkan username (admin/kasir): ")
    password = input("Masukkan password: ")
    
    if username in admin and admin[username] == password:
        print(f"Login berhasil sebagai {username}")
        return username
    else:
        print("Username atau password salah. Coba lagi.")
        return None

# Menampilkan menu
def menampilkan_menu():
    print("\n====== Menu Makanan Burtong ======")
    for i, (nama, harga) in enumerate(makanan, 1):
        print(f"{i}. {nama} - Rp{harga}")

    print("\n====== Menu Minuman Burtong ======")
    for i, (nama, harga) in enumerate(minuman, 1):
        print(f"{i + len(makanan)}. {nama} - Rp{harga}")

# Menu pesan
def pesan():
    pesanan = []
    total = 0

    while True:
        menampilkan_menu()
        pilihan = input("Pilih menu masukkan nomor menu, atau selesai untuk membayar: ").lower()

        if pilihan == "selesai":
            break
        try:
            nomor = int(pilihan)
            if 1 <= nomor <= len(makanan):
                item = makanan[nomor - 1]
            elif len(makanan) + 1 <= nomor <= len(makanan) + len(minuman):
                item = minuman[nomor - len(makanan) - 1]
            else:
                print("Nomor tidak valid. Coba lagi.\n")
                continue
            
            jumlah = int(input(f"Berapa porsi {item[0]}? "))
            if jumlah <= 0:  # Perbaikan: Validasi jumlah minimal 1
                print("Jumlah porsi harus lebih dari 0. Coba lagi.\n")
                continue
            
            harga_total = item[1] * jumlah
            pesanan.append((item[0], jumlah, harga_total))
            total += harga_total
            print(f"Ditambahkan: {jumlah} x {item[0]} = Rp{harga_total}\n")

        except ValueError:
            print("Input salah, tolong masukkan sesuai perintah!\n")

    return pesanan, total

# Sistem bayar
def checkout(pesanan, total):
    print("\n===== Struk Pesanan =====")
    for item in pesanan:
        print(f"{item[1]} x {item[0]} = Rp{item[2]}")
    print(f"Total: Rp{total}")
    
    while True:  # Perbaikan: Loop sampai bayar cukup
        try:
            bayar = int(input("Masukkan jumlah bayar: "))
            if bayar >= total:
                kembalian = bayar - total
                print(f"Kembalian: Rp{kembalian}")
                print("Terima kasih telah berbelanja!")
                break  # Keluar loop jika berhasil
            else:
                print("Uang tidak cukup. Silakan bayar lagi.\n")
        except ValueError:
            print("Input jumlah bayar harus berupa angka. Coba lagi.\n")

# Program utama
def utama():
    user = None
    while user is None:
        user = login()  
    while True:
        print("1. Pesan makanan/minuman")
        print("2. Keluar")
        pilihan = input("Pilih opsi: ")
        
        if pilihan == "1":
            pesanan, total = pesan()
            if pesanan:  # Hanya checkout jika ada pesanan
                checkout(pesanan, total)
        elif pilihan == "2":
            print("Terima kasih!")
            break
        else:
            print("Pilihan tidak jelas.\n")

# Jalankan program
if __name__ == "__main__":
    utama()
