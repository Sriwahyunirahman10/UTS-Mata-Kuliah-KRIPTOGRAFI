import hashlib

database_users = {}
def hash_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()


def registrasi(username, password):
    print("\n" + "=" * 50)
    print("        PROSES REGISTRASI USER")
    print("=" * 50)

    if username in database_users:
        print(f"[GAGAL] Username '{username}' sudah terdaftar!")
        return False

    hash_password = hash_sha256(password)
    database_users[username] = hash_password

    print(f"  Username     : {username}")
    print(f"  Password Asli: {password}")
    print(f"  Hash SHA-256 : {hash_password}")
    print("-" * 50)
    print("[SUKSES] Registrasi berhasil! Password disimpan dalam bentuk hash.")
    return True


def login(username, password):
    print("\n" + "=" * 50)
    print("           PROSES LOGIN USER")
    print("=" * 50)

    if username not in database_users:
        print(f"[GAGAL] Username '{username}' tidak ditemukan!")
        return False

    hash_input = hash_sha256(password)
    hash_tersimpan = database_users[username]

    print(f"  Username       : {username}")
    print(f"  Hash Input     : {hash_input}")
    print(f"  Hash Tersimpan : {hash_tersimpan}")
    print("-" * 50)

    if hash_input == hash_tersimpan:
        print(f"[SUKSES] Login Berhasil! Selamat datang, {username}!")
        return True
    else:
        print("[GAGAL] Login Gagal! Password salah.")
        return False


def tampilkan_database():
    print("\n" + "=" * 50)
    print("       DATABASE USER (Hash Password)")
    print("=" * 50)
    if not database_users:
        print("  (Belum ada user terdaftar)")
    else:
        for i, (user, hash_pass) in enumerate(database_users.items(), 1):
            print(f"  {i}. Username : {user}")
            print(f"     SHA-256  : {hash_pass}")
            print()
    print("=" * 50)


def menu_interaktif():
    print("\n" + "=" * 50)
    print("   SISTEM REGISTRASI & LOGIN SHA-256")
    print("=" * 50)

    while True:
        print("\n  [1] Registrasi User Baru")
        print("  [2] Login")
        print("  [3] Lihat Database User")
        print("  [4] Keluar")
        pilihan = input("\n  Pilih menu (1-4): ").strip()

        if pilihan == "1":
            uname = input("  Masukkan username : ").strip()
            passw = input("  Masukkan password : ").strip()
            registrasi(uname, passw)

        elif pilihan == "2":
            uname = input("  Masukkan username : ").strip()
            passw = input("  Masukkan password : ").strip()
            login(uname, passw)

        elif pilihan == "3":
            tampilkan_database()

        elif pilihan == "4":
            print("\n  Program selesai. Terima kasih!\n")
            break

        else:
            print("  Pilihan tidak valid. Coba lagi.")


if __name__ == "__main__":
    registrasi("wndy", "wndy123")
    registrasi("sri", "sri123")
    registrasi("yuli", "yuli123")
    registrasi("anni", "anni123")
    tampilkan_database()
    login("wndy", "wndy123")
    login("sri", "sri123")
    login("yuli", "yuli123")
    login("anni", "anni123")