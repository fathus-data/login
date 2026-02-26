from datetime import datetime

username_benar = "admin"
password_benar = "12345"

percobaan = 0
maksimal = 3

while percobaan < maksimal:
    username = input("Masukkan username: ")
    password = input("Masukkan password: ")

    waktu = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    if username == username_benar and password == password_benar:
        print("Login berhasil!")

        with open("log.txt", "a") as file:
            file.write(f"{waktu} | Username: {username} | Status: BERHASIL\n")

        break

    else:
        percobaan += 1
        print("Login gagal!")

        with open("log.txt", "a") as file:
            file.write(f"{waktu} | Username: {username} | Status: GAGAL\n")

        print("Sisa percobaan:", maksimal - percobaan)

if percobaan == maksimal:
    print("Akun terkunci!")