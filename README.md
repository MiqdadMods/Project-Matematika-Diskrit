# Implementasi Operasi Himpunan dalam Seleksi Penerima Beasiswa

Proyek mata kuliah **Matematika Diskrit** (NIM: F1E126086).

Program Python sederhana yang menunjukkan bagaimana **operasi himpunan** (irisan, gabungan, dan komplemen) dapat dipakai untuk menyeleksi penerima beasiswa secara sistematis dan objektif.

## Studi Kasus

Mahasiswa berhak menerima beasiswa jika memenuhi kriteria berikut:

| Himpunan | Kriteria | Anggota |
|----------|----------|---------|
| A | IPK minimal 3.50 | Andi, Budi, Citra, Eka |
| B | Aktif dalam organisasi | Andi, Citra, Dina, Eka |
| C | Pernah mengikuti PKM | Andi, Budi, Eka, Fajar |

Semesta pembicaraan: `{Andi, Budi, Citra, Dina, Eka, Fajar}`

## Operasi Himpunan yang Digunakan

| Operasi | Notasi | Kode Python | Fungsi |
|---------|--------|-------------|--------|
| Irisan | A ∩ B ∩ C | `A & B & C` | Mahasiswa yang memenuhi **semua** kriteria |
| Gabungan | A ∪ B ∪ C | `A \| B \| C` | Mahasiswa yang memenuhi **minimal satu** kriteria |
| Komplemen | Aᶜ | `mahasiswa - A` | Mahasiswa yang **tidak** memenuhi syarat IPK |

## Cara Menjalankan

Pastikan Python 3 sudah terpasang, lalu jalankan:

```bash
python seleksi_beasiswa.py
```

## Contoh Output

```
=== Hasil Seleksi Beasiswa ===
Mahasiswa yang Lolos: {'Andi', 'Eka'}
Minimal Satu Kriteria: {'Andi', 'Budi', 'Citra', 'Dina', 'Eka', 'Fajar'}
Tidak Memenuhi IPK: {'Dina', 'Fajar'}
```

Urutan anggota himpunan pada output bisa berbeda di setiap eksekusi, karena himpunan di Python tidak berurutan.

## Kesimpulan

Dari hasil program, hanya **Andi** dan **Eka** yang memenuhi ketiga kriteria sehingga berhak menerima beasiswa. Operasi himpunan terbukti dapat diterapkan untuk proses seleksi yang terstruktur, logis, dan mudah dipahami.

## Isi Repository

- `seleksi_beasiswa.py`: kode program utama
- `README.md`: dokumentasi proyek
