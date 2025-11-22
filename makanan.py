menu = int(input("Pilih nomor menu (1-5): "))

match menu:
    case 1:
        print("Rekomendasi: Nasi Mentai")
    case 2:
        print("Rekomendasi: Ramen")
    case 3:
        print("Rekomendasi: Spaghetti")
    case 4:
        print("Rekomendasi: Nasi Ayam Geprek")
    case 5:
        print("Rekomendasi: Sushi")
    case _:
        print("Menu tidak tersedia.")