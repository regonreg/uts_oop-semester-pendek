LEBAR_KEBUN = 10
TINGGI_KEBUN = 10

class Ikan:
    """Merepresentasikan seekor ikan di kolam kebun binatang."""
    
    def __init__(self, nama: str, spesies: str, posisi_x: int, posisi_y: int, char: str, energi: int):
        self.nama = nama
        self.spesies = spesies
        self.posisi_x = max(0, min(posisi_x, LEBAR_KEBUN - 1))
        self.posisi_y = max(0, min(posisi_y, TINGGI_KEBUN - 1))
        
        if len(char) != 1:
            self.char = 'I'
        else:
            self.char = char
            
        self.__energi = max(0, min(energi, 100))

    def get_energi(self) -> int:
        """Mengembalikan nilai sisa energi ikan."""
        return self.__energi

    def set_char(self, char: str):
        """Mengubah simbol visual ikan dengan validasi 1 karakter."""
        if len(char) == 1:
            self.char = char

    def gerak(self, dx: int, dy: int):
        """Memindahkan posisi ikan di dalam area akuarium/kolam kebun."""
        if self.__energi <= 0:
            print(f"[Gagal Gerak] {self.nama} kehabisan energi!")
            return

        posisi_baru_x = self.posisi_x + dx
        posisi_baru_y = self.posisi_y + dy

        if 0 <= posisi_baru_x < LEBAR_KEBUN and 0 <= posisi_baru_y < TINGGI_KEBUN:
            self.posisi_x = posisi_baru_x
            self.posisi_y = posisi_baru_y
            self.__energi = max(0, self.__energi - 10)
            print(f"{self.nama} berenang ke ({self.posisi_x}, {self.posisi_y}). Sisa energi: {self.__energi}")
        else:
            print(f"[Gagal Gerak] {self.nama} menabrak kaca akuarium!")

    def bersuara(self):
        """Menampilkan suara khas ikan."""
        print(f"{self.nama} bersuara: Blub blub blub!")

    def istirahat(self):
        """Memulihkan energi ikan sebesar 30 poin."""
        self.__energi = min(100, self.__energi + 30)
        print(f"{self.nama} mengapung tenang untuk istirahat. Energi sekarang: {self.__energi}")

    def menyelam(self, kedalaman: int):
        """Method unik: Ikan menyelam ke kedalaman tertentu."""
        print(f"{self.nama} menyelam hingga kedalaman {kedalaman} meter di bawah permukaan air.")