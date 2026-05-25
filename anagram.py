def cek_anagram(kata1, kata2):
    """
    Fungsi untuk mengecek apakah dua kata merupakan anagram.
    Mengembalikan nilai True jika anagram, dan False jika bukan.
    """
    # Mengubah menjadi huruf kecil
    kata1 = kata1.lower()
    kata2 = kata2.lower()

    # Mengecek apakah jumlah huruf sama
    if len(kata1) == len(kata2):
        # Mengurutkan huruf
        sorted_kata1 = sorted(kata1)
        sorted_kata2 = sorted(kata2)

        # Memandikan hasil urutan
        if sorted_kata1 == sorted_kata2:
            return True
        else:
            return False
    else:
        return False


def main():
    """
    Fungsi utama untuk menangani input pengguna dan menampilkan hasil.
    """
    print("=== PROGRAM CEK ANAGRAM ===")
    input_kata1 = input("Masukkan kata pertama: ")
    input_kata2 = input("Masukkan kata kedua: ")

    # Memanggil fungsi cek_anagram
    apakah_anagram = cek_anagram(input_kata1, input_kata2)

    # Menampilkan output berdasarkan hasil return fungsi
    if apakah_anagram:
        print(f"\nHasil: {input_kata1} dan {input_kata2} adalah anagram.")
    else:
        print(f"\nHasil: {input_kata1} dan {input_kata2} bukan anagram.")


# Memastikan fungsi main() langsung berjalan saat file di eksekusi
if __name__ == "__main__":
    main()
