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

5. Install library yang dibutuhkan:

   ```powershell
   pip install requests python-dotenv
   ```

6. Buat file `.env` di folder project dan isi dengan GitHub Personal Access Token milik sendiri:

   ```env
   GITHUB_TOKEN=isi_token_github_kamu
   ```

7. Jalankan program:

   ```powershell
   python main.py
   ```

8. Masukkan username GitHub yang ingin dicari.

**Catatan Keamanan:** File `.env` berisi token rahasia dan tidak boleh diunggah ke GitHub atau dibagikan kepada orang lain.

![Hasil Program GitHub Profile Viewer](screenshot.png)