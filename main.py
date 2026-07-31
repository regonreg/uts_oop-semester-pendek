from burung import Burung
from harimau import Harimau
from ikan import Ikan
from kebun_binatang import KebunBinatang

def main():
    print("==================================================")
    print("      DEMO SIMULASI KEBUN BINATANG (UTS OOP)     ")
    print("==================================================\n")

    # 1. Instansiasi Pengelola Kebun Binatang
    zoo = KebunBinatang("Gembira Loka Zoo")

    # 2. Instansiasi Minimal 3 Object Hewan Berbeda
    elang = Burung(nama="Rio", spesies="Elang Jawa", posisi_x=2, posisi_y=3, char="B", energi=25)
    tiger = Harimau(nama="Shera", spesies="Harimau Sumatra", posisi_x=5, posisi_y=5, char="H", energi=80)
    koi = Ikan(nama="Nemo", spesies="Ikan Koi", posisi_x=8, posisi_y=1, char="I", energi=15)

    # 3. Menambahkan Hewan ke Pengelola
    zoo.tambah_hewan(elang)
    zoo.tambah_hewan(tiger)
    zoo.tambah_hewan(koi)

    # 4. Tampilkan Peta Awal
    zoo.show_garden()

    # 5. Uji Coba Method Wajib & Unik Setiap Hewan
    print("--- 1. UJI COBA BURUNG (Rio) ---")
    elang.bersuara()
    elang.terbang(50)  # Method Unik
    elang.gerak(1, 1)  # Gerak normal
    elang.gerak(10, 0) # Tes Melebihi Batas (Ditolak)
    
    print("\n--- 2. UJI COBA HARIMAU (Shera) ---")
    tiger.bersuara()
    tiger.menerkam()   # Method Unik
    tiger.gerak(-1, 2)

    print("\n--- 3. UJI COBA IKAN (Nemo) ---")
    koi.bersuara()
    koi.menyelam(5)    # Method Unik
    koi.gerak(0, 1)    # Akan mencoba bergerak tetapi energi tinggal sedikit

    # 6. Tampilkan Hewan Lemah (Uji Coba hitung_hewan_lemah)
    print("\n--- CHECKUP KESEHATAN HEWAN ---")
    zoo.hitung_hewan_lemah(ambang_energi=30)

    # 7. Memulihkan Energi Hewan Lemah
    print("--- MEMULIHKAN HEWAN LEMAH ---")
    elang.istirahat()
    koi.istirahat()

    # 8. Tampilkan Peta Akhir
    zoo.show_garden()

if __name__ == "__main__":
    main()