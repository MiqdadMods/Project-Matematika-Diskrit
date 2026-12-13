# Implementasi Operasi Himpunan dalam Seleksi Penerima Beasiswa
# Matematika Diskrit - F1E126086

# Data Mahasiswa
mahasiswa = {"Andi", "Budi", "Citra", "Dina", "Eka", "Fajar"}
A = {"Andi", "Budi", "Citra", "Eka"}    # IPK ≥ 3.50
B = {"Andi", "Citra", "Dina", "Eka"}    # Aktif Organisasi
C = {"Andi", "Budi", "Eka", "Fajar"}    # Pernah PKM

irisan = A & B & C
gabungan = A | B | C
komplemen = mahasiswa - A

print("=== Hasil Seleksi Beasiswa ===")
print("Mahasiswa yang Lolos:", irisan)
print("Minimal Satu Kriteria:", gabungan)
print("Tidak Memenuhi IPK:", komplemen)
