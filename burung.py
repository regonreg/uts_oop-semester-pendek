LEBAR_KEBUN = 10
TINGGI_KEBUN = 10

class Burung:
    """Merepresentasikan seekor burung di kebun binatang."""
    
    def __init__(self, nama: str, spesies: str, posisi_x: int, posisi_y: int, char: str, energi: int):
        self.nama = nama
        self.spesies = spesies
        self.posisi_x = max(0, min(posisi_x, LEBAR_KEBUN - 1))
        self.posisi_y = max(0, min(posisi_y, TINGGI_KEBUN - 1))
        
        # Validasi karakter visual (harus 1 karakter)
        if len(char) != 1:
            self.char = 'B'
        else:
            self.char = char
            
        self.__energi = max(0, min(energi, 100))

    def get_energi(self) -> int:
        """Mengembalikan nilai sisa energi burung."""
        return self.__energi

    def set_char(self, char: str):
        """Mengubah simbol visual burung dengan validasi 1 karakter."""
        if len(char) == 1:
            self.char = char

    def gerak(self, dx: int, dy: int):
        """Memindahkan posisi burung jika energi mencukupi dan tidak keluar batas kebun."""
        if self.__energi <= 0:
            print(f"[Gagal Gerak] {self.nama} kehabisan energi!")
            return

        posisi_baru_x = self.posisi_x + dx
        posisi_baru_y = self.posisi_y + dy

        # Validation clamping batas kebun (0 sampai LEBAR_KEBUN - 1)
        if 0 <= posisi_baru_x < LEBAR_KEBUN and 0 <= posisi_baru_y < TINGGI_KEBUN:
            self.posisi_x = posisi_baru_x
            self.posisi_y = posisi_baru_y
            self.__energi = max(0, self.__energi - 10)
            print(f"{self.nama} berpindah ke ({self.posisi_x}, {self.posisi_y}). Sisa energi: {self.__energi}")
        else:
            print(f"[Gagal Gerak] Pergerakan {self.nama} melebihi batas kebun binatang!")

    def bersuara(self):
        """Menampilkan suara khas burung."""
        print(f"{self.nama} bersuara: Cwit cwit! Kicauuu!")

    def istirahat(self):
        """Memulihkan energi burung sebesar 30 poin."""
        self.__energi = min(100, self.__energi + 30)
        print(f"{self.nama} beristirahat di dahan. Energi sekarang: {self.__energi}")

    def terbang(self, tinggi: int):
        """Method unik: Burung terbang di ketinggian tertentu."""
        if self.__energi >= 15:
            self.__energi -= 15
            print(f"{self.nama} mengepakkan sayap dan terbang di ketinggian {tinggi} meter! Sisa energi: {self.__energi}")
        else:
            print(f"{self.nama} terlalu lelah untuk terbang.")