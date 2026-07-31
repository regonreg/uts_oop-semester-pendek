# 🦁 Simulasi Kebun Binatang — Tugas UTS OOP (Python)

Proyek ini adalah simulasi kebun binatang berbasis **Object-Oriented Programming (OOP)** menggunakan bahasa Python tanpa menggunakan konsep *inheritance*. Dibuat untuk memenuhi kriteria Ujian Tengah Semester mata kuliah Pemrograman Berorientasi Objek.

---

## 🚀 Fitur Utama

- **Encapsulation & Validasi Strict:**
  - Atribut energi bersifat *private* (`__energi`) untuk mencegah akses langsung dari luar class.
  - Karakter visual hewan divalidasi tepat 1 karakter (`char`).
- **Peta Grid 10x10:**
  - Pengelola (`KebunBinatang`) menampilkan koordinat seluruh hewan secara visual melalui `show_garden()`.
- **Manajemen Kondisi Hewan:**
  - Fitur `hitung_hewan_lemah()` untuk mendeteksi hewan yang energinya di bawah ambang batas (< 30).
- **Multi-File Modular Architecture:**
  - Setiap class dipisah ke dalam file terpisah demi kerapihan struktur kode (*Single Responsibility Principle*).

---

## 📁 Struktur File Proyek

```text
uts_oop-semester-pendek
│
├── burung.py          # Class Burung (Method Unik: terbang)
├── harimau.py         # Class Harimau (Method Unik: menerkam)
├── ikan.py            # Class Ikan (Method Unik: menyelam)
├── kebun_binatang.py  # Class Pengelola Kebun Binatang
└── main.py            # File utama untuk running demo program
