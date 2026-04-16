# Simulasi Model Komunikasi: Request-Response vs Publish-Subscribe

Aplikasi ini adalah simulasi visual berbasis Python + Tkinter untuk membandingkan model komunikasi:

- Request-Response
- Publish-Subscribe

Simulasi menampilkan:

- Perubahan suhu global (acak tiap 2 detik)
- Status cuaca (`Panas` / `Hujan`)
- Alur komunikasi pada kedua model
- Tabel metrik perbandingan (latensi, total pesan, throughput)

## 1. Clone Repository

Jalankan perintah berikut di terminal:

```bash
git clone <URL_REPOSITORY_KAMU>
cd "Tugas 2"
```

Catatan:

- Ganti `<URL_REPOSITORY_KAMU>` dengan URL GitHub/GitLab repo kamu.
- Jika nama folder hasil clone berbeda, sesuaikan perintah `cd`.

## 2. Cek Python

Pastikan Python sudah terpasang.

### Windows (PowerShell)

```powershell
python --version
```

### macOS/Linux

```bash
python3 --version
```

Disarankan Python 3.10+.

## 3. Jalankan Aplikasi

Di root project, jalankan:

### Windows

```powershell
python Tugas2.py
```

### macOS/Linux

```bash
python3 Tugas2.py
```

## 4. Verifikasi Tampilan Visual

Jika berhasil, akan muncul jendela GUI dengan judul:

`Simulasi Model Komunikasi: Req-Res vs Pub-Sub`

Yang terlihat di aplikasi:

- Panel kiri:
  - Pengaturan simulasi
  - Input `Latensi Jaringan (ms)`
  - Tombol `Mulai Simulasi`
  - Info suhu global dan status cuaca
- Panel kanan:
  - Canvas visual model Request-Response
  - Canvas visual model Publish-Subscribe
  - Tabel metrik perbandingan

## 5. Cara Pakai Singkat

1. Atur nilai `Latensi Jaringan (ms)` (contoh: `200`).
2. Klik tombol `Mulai Simulasi`.
3. Amati perubahan warna/alur garis komunikasi di kedua model.
4. Lihat update metrik throughput dan total pesan pada tabel.
5. Klik `Hentikan Simulasi` untuk berhenti.

---

Selamat mencoba simulasi.
Jika kamu mau, saya juga bisa bantu tambahkan screenshot tampilan aplikasi ke README ini.
