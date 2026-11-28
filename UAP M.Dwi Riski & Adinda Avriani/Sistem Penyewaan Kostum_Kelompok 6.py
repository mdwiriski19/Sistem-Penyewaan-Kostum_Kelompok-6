from datetime import datetime, timedelta

kostum = [
    ("K001", "Kostum Naruto", 25000, 5),
    ("K002", "Kostum Anime", 30000, 4),
    ("K003", "Kostum Adat Jawa", 40000, 3),
    ("K004", "Kostum Superhero", 35000, 4),
    ("K005", "Kostum Tari", 45000, 5)
]
penyewaan = {}
nomor_transaksi = 1
akun = {"admin": {"password": "admin123", "role": "admin"}}


def tanggal_valid(pesan):
    while True:
        try:
            return datetime.strptime(input(pesan), "%d-%m-%Y").date()
        except ValueError:
            print("Format tanggal salah. Gunakan DD-MM-YYYY.")


def input_angka(pesan, minimal=0):
    while True:
        try:
            teks = input(pesan)

            teks = teks.replace(",", "")
            teks = teks.replace(".", "")

            angka = int(teks)

            if angka < minimal:
                print(f"Angka minimal {minimal}!")
            else:
                return angka

        except ValueError:
            print("Input harus berupa angka bulat!")

def login():
    print("\n=== LOGIN ===")
    username = input("Username: ")
    password = input("Password: ")
    if username in akun and akun[username]["password"] == password:
        print("Login berhasil! Selamat datang,", username)
        return username, akun[username]["role"]
    print("Username atau password salah!")
    return None, None


def registrasi_client():
    print("\n=== REGISTRASI CLIENT ===")
    username = input("Buat username: ").strip()
    if not username or username in akun:
        print("Username kosong atau sudah digunakan!")
        return
    password = input("Buat password: ")
    if not password:
        print("Password tidak boleh kosong!")
        return
    akun[username] = {"password": password, "role": "client"}
    print("Registrasi berhasil! Silakan login.")


def tampilkan_kostum():
    print("\n=== DAFTAR KOSTUM ===")
    for kode, nama, harga, stok in kostum:
        print(f"Kode: {kode} | Nama: {nama} | Harga: Rp{harga:,}/hari | Stok: {stok}")


def cari_index(kode):
    for i, item in enumerate(kostum):
        if item[0] == kode:
            return i
    return -1

def tambah_kostum():
    kode = input("Kode kostum: ").strip().upper()
    if cari_index(kode) != -1:
        print("Kode sudah digunakan!")
        return
    nama = input("Nama kostum: ").strip()
    if not nama:
        print("Nama tidak boleh kosong!")
        return
    harga = input_angka("Harga per hari: ", 1)
    stok = input_angka("Stok: ", 0)
    kostum.append((kode, nama, harga, stok))
    print("Kostum berhasil ditambahkan!")


def ubah_kostum():
    tampilkan_kostum()
    kode = input("Kode kostum yang diubah: ").strip().upper()
    i = cari_index(kode)
    if i == -1:
        print("Kostum tidak ditemukan!")
        return
    lama = kostum[i]
    nama = input(f"Nama baru [{lama[1]}]: ").strip() or lama[1]
    harga = input_angka(f"Harga baru [{lama[2]}]: ", 1)
    stok = input_angka(f"Stok baru [{lama[3]}]: ", 0)
    kostum[i] = (kode, nama, harga, stok)
    print("Data kostum berhasil diubah!")


def hapus_kostum():
    tampilkan_kostum()
    kode = input("Kode kostum yang dihapus: ").strip().upper()
    i = cari_index(kode)
    if i == -1:
        print("Kostum tidak ditemukan!")
        return
    if any(d["kode"] == kode and d["status"] != "Dikembalikan" for d in penyewaan.values()):
        print("Kostum masih memiliki transaksi aktif!")
        return
    if input("Yakin hapus? (y/n): ").lower() == "y":
        kostum.pop(i)
        print("Kostum berhasil dihapus!")


def menu_crud():
    while True:
        print("\n=== KELOLA KOSTUM ===\n1. Lihat\n2. Tambah\n3. Ubah\n4. Hapus\n5. Kembali")
        p = input_angka("Pilih menu: ")
        if p == 1:
            tampilkan_kostum()
        elif p == 2:
            tambah_kostum()
        elif p == 3:
            ubah_kostum()
        elif p == 4:
            hapus_kostum()
        elif p == 5:
            break
        else:
            print("Pilihan tidak tersedia!")


def sewa_kostum(username):
    global nomor_transaksi

    tampilkan_kostum()

    kode = input("Kode kostum: ").strip().upper()
    i = cari_index(kode)

    if i == -1:
        print("Kostum tidak ditemukan!")
        return

    kode, nama, harga, stok = kostum[i]

    if stok == 0:
        print("Kostum sedang habis!")
        return

    nama_pelanggan = input("Nama pelanggan: ").strip()
    jumlah = input_angka("Jumlah kostum: ", 1)
    lama = input_angka("Lama sewa (hari): ", 1)

    if jumlah > stok:
        print("Stok tidak mencukupi!")
        return

    tgl_sewa = tanggal_valid(
        "Tanggal penyewaan (DD-MM-YYYY): "
    )

    tgl_ambil = tanggal_valid(
        "Tanggal pengambilan kostum (DD-MM-YYYY): "
    )

    if tgl_ambil < tgl_sewa:
        print("Tanggal pengambilan tidak boleh sebelum tanggal sewa!")
        return

    tgl_rencana = tgl_ambil + timedelta(days=lama)

    total = harga * jumlah * lama

    tid = f"TR{nomor_transaksi:03d}"

    penyewaan[tid] = {
        "username": username,
        "nama": nama_pelanggan,
        "kode": kode,
        "kostum": nama,
        "jumlah": jumlah,
        "lama_sewa": lama,
        "tanggal_sewa": tgl_sewa,
        "tanggal_rencana_ambil": tgl_ambil,
        "tanggal_rencana": tgl_rencana,
        "tanggal_ambil": None,
        "tanggal_kembali": None,
        "total": total,
        "denda": 0,
        "status": "Belum Diambil"
    }

    kostum[i] = (
        kode,
        nama,
        harga,
        stok - jumlah
    )

    nomor_transaksi += 1

    print("\n=== PENYEWAAN BERHASIL ===")
    print("ID Transaksi         :", tid)
    print("Nama pelanggan       :", nama_pelanggan)
    print("Kostum               :", nama)
    print("Jumlah               :", jumlah)
    print("Tanggal penyewaan    :", tgl_sewa.strftime("%d-%m-%Y"))
    print("Tanggal pengambilan  :", tgl_ambil.strftime("%d-%m-%Y"))
    print("Rencana pengembalian :", tgl_rencana.strftime("%d-%m-%Y"))
    print("Total biaya          : Rp", format(total, ","))
    print("Status               : Belum Diambil")

    print("\nSimpan ID transaksi untuk pengambilan kostum.")

def ambil_kostum(username, role):
    print("\n=== PENGAMBILAN KOSTUM ===")

    tid = input("Masukkan ID transaksi: ").strip().upper()

    if tid not in penyewaan:
        print("Transaksi tidak ditemukan!")
        return

    d = penyewaan[tid]

    if role == "client" and d["username"] != username:
        print("Transaksi ini bukan milik Anda!")
        return

    if d["status"] != "Belum Diambil":
        print("Kostum tidak bisa diambil!")
        print("Status:", d["status"])
        return

    print("Nama pelanggan :", d["nama"])
    print("Kostum          :", d["kostum"])
    print("Jumlah          :", d["jumlah"])
    print(
        "Tanggal pengambilan:",
        d["tanggal_rencana_ambil"].strftime("%d-%m-%Y")
    )

    konfirmasi = input(
        "Konfirmasi pengambilan kostum? (y/n): "
    ).lower()

    if konfirmasi != "y":
        print("Pengambilan dibatalkan.")
        return

    d["tanggal_ambil"] = d["tanggal_rencana_ambil"]
    d["status"] = "Sedang Disewa"

    print("\nPengambilan kostum berhasil!")
    print("ID Transaksi :", tid)
    print("Kostum       :", d["kostum"])
    print("Status       :", d["status"])

def kembalikan_kostum(username, role):
    tid = input("ID transaksi: ").strip().upper()
    if tid not in penyewaan:
        print("Transaksi tidak ditemukan!")
        return
    d = penyewaan[tid]
    if role == "client" and d["username"] != username:
        print("Transaksi ini bukan milik Anda!")
        return
    if d["status"] == "Belum Diambil":
        print("Kostum belum diambil!")
        return
    if d["status"] == "Dikembalikan":
        print("Kostum sudah dikembalikan!")
        return
    tgl = tanggal_valid("Tanggal pengembalian (DD-MM-YYYY): ")
    if tgl < d["tanggal_ambil"]:
        print("Tanggal pengembalian tidak boleh sebelum tanggal pengambilan!")
        return
    terlambat = max(0, (tgl - d["tanggal_rencana"]).days)
    denda = terlambat * 10000 * d["jumlah"]
    d["tanggal_kembali"] = tgl
    d["denda"] = denda
    d["status"] = "Dikembalikan"
    i = cari_index(d["kode"])
    if i != -1:
        k, n, h, s = kostum[i]
        kostum[i] = (k, n, h, s + d["jumlah"])
    print(f"Terlambat: {terlambat} hari | Denda: Rp{denda:,} | Total: Rp{d['total'] + denda:,}")


def tampilkan_transaksi(username, role):
    print("\n=== DATA PENYEWAAN ===")

    ada = False

    for tid, d in penyewaan.items():

        if role == "admin" or d["username"] == username:
            ada = True

            ambil = (
                d["tanggal_ambil"].strftime("%d-%m-%Y")
                if d["tanggal_ambil"] else "-"
            )

            kembali = (
                d["tanggal_kembali"].strftime("%d-%m-%Y")
                if d["tanggal_kembali"] else "-"
            )

            print(f"\nID Transaksi: {tid}")
            print(f"Client: {d['username']}")
            print(f"Nama pelanggan: {d['nama']}")
            print(f"Kostum: {d['kostum']}")
            print(f"Jumlah: {d['jumlah']}")
            print(f"Lama sewa: {d['lama_sewa']} hari")
            print(f"Status: {d['status']}")

            print(
                "Tanggal sewa:",
                d["tanggal_sewa"].strftime("%d-%m-%Y")
            )

            print(
                "Rencana pengambilan:",
                d["tanggal_rencana_ambil"].strftime("%d-%m-%Y")
            )

            print(
                "Tanggal diambil:",
                ambil
            )

            print(
                "Rencana pengembalian:",
                d["tanggal_rencana"].strftime("%d-%m-%Y")
            )

            print(
                "Tanggal dikembalikan:",
                kembali
            )

            print(
                "Biaya sewa: Rp",
                format(d["total"], ",")
            )

            print(
                "Denda: Rp",
                format(d["denda"], ",")
            )

            print(
                "Total pembayaran: Rp",
                format(d["total"] + d["denda"], ",")
            )

            print("-----------------------------")

    if not ada:
        print("Belum ada transaksi.")
def menu_admin(username):
    while True:
        print("\n=== MENU ADMIN ===\n1. Kelola kostum \n2. Lihat semua penyewaan\n3. Logout\n4. Keluar")
        p = input_angka("Pilih menu: ")
        if p == 1:
            menu_crud()
        elif p == 2:
            tampilkan_transaksi(username, "admin")
        elif p == 3:
            break
        elif p == 4:
            raise SystemExit
        else:
            print("Pilihan tidak tersedia!")


def menu_client(username):
    while True:
        print("\n=== MENU CLIENT ===\n1. Lihat kostum\n2. Sewa kostum\n3. Ambil kostum\n4. Kembalikan kostum\n5. Lihat transaksi saya\n6. Logout\n7. Keluar")
        p = input_angka("Pilih menu: ")
        if p == 1:
            tampilkan_kostum()
        elif p == 2:
            sewa_kostum(username)
        elif p == 3:
            ambil_kostum(username, "client")
        elif p == 4:
            kembalikan_kostum(username, "client")
        elif p == 5:
            tampilkan_transaksi(username, "client")
        elif p == 6:
            break
        elif p == 7:
            raise SystemExit
        else:
            print("Pilihan tidak tersedia!")


while True:
    print("\n=== SISTEM PENYEWAAN KOSTUM ===\n1. Login\n2. Registrasi Client\n3. Keluar")
    p = input_angka("Pilih menu: ")
    if p == 1:
        username, role = login()
        if role == "admin":
            menu_admin(username)
        elif role == "client":
            menu_client(username)
    elif p == 2:
        registrasi_client()
    elif p == 3:
        print("Program ditutup.")
        break
    else:
        print("Pilihan tidak tersedia!")
