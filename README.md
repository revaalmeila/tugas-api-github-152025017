- **Nama:** Reva Almeila Putri
- **NIM:** 152025017

GitHub Profile Viewer merupakan program berbasis Python yang menggunakan GitHub REST API untuk mengambil dan menampilkan informasi profil pengguna GitHub.

- Mengambil username GitHub.
- Menampilkan nama pengguna.
- Menampilkan jumlah repository publik.
- Menampilkan jumlah followers dan following.
- Menampilkan tanggal pembuatan akun.
- Menampilkan 5 repository pertama beserta bahasa pemrogramannya.

- Python
- Requests
- Python-dotenv
- GitHub REST API
- Git dan GitHub

1. Install Python.
2. Clone repository GitHub.
3. Masuk ke folder project.
4. Buat dan aktifkan virtual environment:

   ```powershell
   python -m venv venv
   venv\Scripts\activate
   ```

5. Install library:

   ```powershell
   pip install requests python-dotenv
   ```

6. Buat file `.env` dan isi dengan token GitHub milik sendiri:

   ```env
   GITHUB_TOKEN=isi_token_github_kamu
   ```

7. Jalankan program:

   ```powershell
   python main.py
   ```

8. Masukkan username GitHub yang ingin dicari.

**Catatan Keamanan:** File `.env` berisi token rahasia. Jangan unggah file tersebut ke GitHub atau membagikannya kepada orang lain.

![Hasil Program GitHub Profile Viewer](screenshot.png)

1. Inisialisasi repository.
2. Menambahkan program GitHub Profile Viewer.
3. Memperbarui program dan menambahkan screenshot.
4. Menambahkan dokumentasi dan informasi penggunaan program.