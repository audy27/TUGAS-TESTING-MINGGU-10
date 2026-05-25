def cek_status_kabisat(tahun):
    """
    Fungsi untuk mengecek apakah sebuah tahun merupakan tahun kabisat.
    Mengembalikan string 'Kabisat' atau 'Bukan Kabisat'.
    """
    # Jika tahun dapat dibagi 100 maka termasuk century year
    # Century year dapat dibagi 400 maka tahun tersebut adalah tahun kabisat
    if (tahun % 100 == 0) and (tahun % 400 == 0):  # [cite: 255, 258]
        return 'Kabisat'                            # [cite: 259]

    # Jika tahun tidak dapat dibagi 400 maka bukan century year
    # Bukan century year jika dapat dibagi 4 maka tahun tersebut adalah tahun kabisat
    elif (tahun % 100 != 0) and (tahun % 4 == 0):   # [cite: 260, 262]
        return 'Kabisat'                            # [cite: 263]

    # Jika kedua syarat diatas tidak memenuhi maka tahun tersebut bukan tahun kabisat
    else:                                           # [cite: 264]
        return 'Bukan Kabisat'                      # [cite: 266]


def main():
    """
    Fungsi utama untuk menangani input dari pengguna dan menampilkan hasil.
    """
    print("=== PROGRAM CEK TAHUN KABISAT ===")
    number_of_year = int(input("Berapa banyak tahun yang ingin kamu ketahui? "))  # [cite: 251]
    year_input = []                                                               # [cite: 252]
    
    # Melakukan perulangan untuk mengambil input tahun
    for _ in range(0, number_of_year):                                           # [cite: 253]
        year_input.append(int(input("Masukkan tahun= ")))                        # [cite: 254]

    print("\n--- Hasil Evaluasi ---")
    # Melakukan perulangan untuk mengecek dan mencetak hasil setiap tahun
    for i in year_input:                                                          # [cite: 257]
        # Memanggil fungsi cek_status_kabisat
        res = cek_status_kabisat(i)
        print(i, res)                                                             # [cite: 267]


# Memastikan fungsi main() langsung berjalan saat file dieksekusi
if __name__ == "__main__":
    main()
