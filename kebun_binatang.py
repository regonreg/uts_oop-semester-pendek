LEBAR_KEBUN = 10
TINGGI_KEBUN = 10

class KebunBinatang:
    """Pengelola utama fasilitas kebun binatang dan tata letak hewan."""
    
    def __init__(self, nama_kebun: str):
        self.nama_kebun = nama_kebun
        self.__daftar_hewan = []  # Private list attribute

    def get_daftar_hewan(self) -> list:
        """Mengembalikan daftar seluruh hewan di kebun binatang."""
        return self.__daftar_hewan

    def tambah_hewan(self, hewan):
        """Menambahkan objek hewan baru ke dalam daftar pengelola."""
        self.__daftar_hewan.append(hewan)
        print(f"[Sistem] Berhasil menambahkan {hewan.nama} ({hewan.spesies}) ke {self.nama_kebun}.")

    def show_garden(self):
        """Menampilkan posisi seluruh hewan dalam bentuk grid teks (10x10)."""
        # Inisialisasi grid kosong dengan karakter '.'
        grid = [['.' for _ in range(LEBAR_KEBUN)] for _ in range(TINGGI_KEBUN)]

        # Menandai posisi tiap hewan pada grid
        for h in self.__daftar_hewan:
            grid[h.posisi_y][h.posisi_x] = h.char

        print(f"\n================ PETA GRID {self.nama_kebun.upper()} ================")
        for baris in grid:
            print(" ".join(baris))
        print("=========================================================\n")

    def hitung_hewan_lemah(self, ambang_energi: int = 30):
        """Menampilkan dan mengembalikan daftar hewan yang energinya di bawah nilai ambang."""
        print(f"--- DAFTAR HEWAN LEMAH (Energi < {ambang_energi}) ---")
        jumlah_lemah = 0
        for h in self.__daftar_hewan:
            if h.get_energi() < ambang_energi:
                print(f"- {h.nama} ({h.spesies}) | Energi Sisa: {h.get_energi()}")
                jumlah_lemah += 1
        
        if jumlah_lemah == 0:
            print("Semua hewan dalam kondisi fit dan sehat!")
        print("---------------------------------------------------\n")