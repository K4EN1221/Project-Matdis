
# ==================================================
# PROJECT BASED LEARNING - MATEMATIKA DISKRIT
# FOOD CLASSIFIER: JUNK FOOD VS HEALTHY FOOD
# KELOMPOK 2
# ==================================================


# 1. MODEL MATEMATIKA (HIMPUNAN)

# Himpunan makanan sehat
healthy_food = {
    "apel", "pisang", "jeruk", "mangga",
    "bayam", "brokoli", "wortel",
    "ikan", "telur", "oatmeal"
}

# Himpunan makanan junk food
junk_food = {
    "burger", "pizza", "kentang goreng",
    "mie instan", "donat", "sosis",
    "keripik", "permen", "nugget"
}


# 2. FUNGSI PEMETAAN MAKANAN

def build_model():
    model = {
        "Healthy Food": healthy_food,
        "Junk Food": junk_food
    }
    return model


# 3. ALGORITMA KLASIFIKASI

def classify_food(nama_makanan):

    makanan = nama_makanan.lower().strip()

    if makanan in healthy_food:
        return "Healthy Food"

    elif makanan in junk_food:
        return "Junk Food"

    else:
        return "Other Food"


# 4. INPUT DATA

def input_data():
    print("\nMasukkan nama makanan")
    makanan = input("Nama makanan: ")

    return makanan


# 5. OUTPUT HASIL KLASIFIKASI

def display_result(makanan, kategori):

    print("\n" + "=" * 45)
    print("          HASIL KLASIFIKASI")
    print("=" * 45)

    print("Nama Makanan :", makanan.title())
    print("Kategori     :", kategori)

    if kategori == "Healthy Food":
        print("Keterangan   : Makanan termasuk kategori sehat.")

    elif kategori == "Junk Food":
        print("Keterangan   : Makanan termasuk kategori junk food.")

    else:
        print("Keterangan   : Data makanan belum tersedia.")

    print("=" * 45)


# 6. TESTING PROGRAM

def testing():

    test_cases = [
        ("apel", "Healthy Food"),
        ("burger", "Junk Food"),
        ("ikan", "Healthy Food"),
        ("pizza", "Junk Food"),
        ("nasi putih", "Other Food"),
        ("", "Other Food")
    ]

    print("\n========== PROGRAM TESTING ==========")

    berhasil = 0

    for makanan, expected in test_cases:

        actual = classify_food(makanan)

        if actual == expected:
            status = "PASS"
            berhasil += 1
        else:
            status = "FAIL"

        print(
            makanan if makanan else "(kosong)",
            "| Expected:", expected,
            "| Actual:", actual,
            "|", status
        )

    print("-------------------------------------")
    print("Total Pengujian :", len(test_cases))
    print("Berhasil        :", berhasil)
    print("Gagal           :", len(test_cases) - berhasil)
    print("=====================================")


# 7. PROGRAM UTAMA

def main():

    print("=" * 45)
    print("          FOOD CLASSIFIER")
    print("       JUNK FOOD VS HEALTHY FOOD")
    print("=" * 45)

    model = build_model()

    while True:

        print("\nMENU PROGRAM")
        print("1. Klasifikasi Makanan")
        print("2. Testing Program")
        print("3. Keluar")

        pilihan = input("\nPilih menu (1-3): ")

        if pilihan == "1":

            makanan = input_data()

            if makanan.strip() == "":
                print("Nama makanan tidak boleh kosong!")
                continue

            kategori = classify_food(makanan)

            display_result(makanan, kategori)

        elif pilihan == "2":

            testing()

        elif pilihan == "3":

            print("\nTerima kasih telah menggunakan")
            print("FOOD CLASSIFIER!")

            break

        else:

            print("Pilihan tidak valid!")


# MENJALANKAN PROGRAM

if __name__ == "__main__":
    main()


# ==================================================
# IDENTITAS KELOMPOK 2
# ==================================================

print("\n" + "=" * 45)
print("             KELOMPOK 2")
print("=" * 45)

print("1. Thoriq Ahmad Ziyad Syafiu")
print("   NIM: 260306050")

print("\n2. Muhammad Fiqri Abdi Rukmansyah")
print("   NIM: 260306029")

print("\n3. Baiq Siti Hawa Indriyani")
print("   NIM: 260306053")

print("\n4. Abyastha Aqila Pranaja")
print("   NIM: 260306023")

print("=" * 45)
print("       FOOD CLASSIFIER PROJECT")
print("       MATEMATIKA DISKRIT")
print("=" * 45)
