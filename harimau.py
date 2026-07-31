LEBAR_KEBUN = 10
TINGGI_KEBUN = 10

class Harimau:
    """Merepresentasikan seekor harimau di kebun binatang."""
    
    def __init__(self, nama: str, spesies: str, posisi_x: int, posisi_y: int, char: str, energi: int):
        self.nama = nama
        self.spesies = spesies
        self.posisi_x = max(0, min(posisi_x, LEBAR_KEBUN - 1))
        self.posisi_y = max(0, min(posisi_y, TINGGI_KEBUN - 1))
        
        if len(char) != 1:
            self.char = 'H'
        else:
            self.char = char
            
        self.__energi = max(0, min(energi, 100))

    def get_energi(self) -> int:
        """Mengembalikan nilai sisa energi harimau."""
        return self.__energi

    def set_char(self, char: str):
        """Mengubah simbol visual harimau dengan validasi 1 karakter."""
        if len(char) == 1:
            self.char = char

    def gerak(self, dx: int, dy: int):
        """Memindahkan posisi harimau dan menguras energi."""
        if self.__energi <= 0:
            print(f"[Gagal Gerak] {self.nama} kehabisan energi!")
            return

        posisi_baru_x = self.posisi_x + dx
        posisi_baru_y = self.posisi_y + dy

        if 0 <= posisi_baru_x < LEBAR_KEBUN and 0 <= posisi_baru_y < TINGGI_KEBUN:
            self.posisi_x = posisi_baru_x
            self.posisi_y = posisi_baru_y
            self.__energi = max(0, self.__energi - 10)
            print(f"{self.nama} melangkah ke ({self.posisi_x}, {self.posisi_y}). Sisa energi: {self.__energi}")
        else:
            print(f"[Gagal Gerak] Pergerakan {self.nama} menabrak pagar kebun!")

    def bersuara(self):
        """Menampilkan suara khas harimau."""
        print(f"{self.nama} bersuara: ROAARRR! Aummm!")

    def istirahat(self):
        """Memulihkan energi harimau sebesar 30 poin."""
        self.__energi = min(100, self.__energi + 30)
        print(f"{self.nama} tidur siang di bawah pohon. Energi sekarang: {self.__energi}")

    def menerkam(self):
        """Method unik: Harimau melakukan aksi menerkam."""
        if self.__energi >= 20:
            self.__energi -= 20
            print(f"{self.nama} melompat dan MENERKAM mangsa! Energi berkurang pesat. Sisa energi: {self.__energi}")
        else:
            print(f"{self.nama} tidak memiliki cukup energi untuk menerkam.")