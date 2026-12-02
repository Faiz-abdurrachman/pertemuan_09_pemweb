# =====================================================================
# STARTER KIT PRAKTIKUM 09: DATABASE SQLITE DENGAN FLASK-SQLALCHEMY
# =====================================================================
# Tampilan HTML & CSS sudah lengkap di folder templates/ dan static/.
# Ikuti [LANGKAH 1] sampai [LANGKAH 7] berurutan dari ATAS ke BAWAH!

from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'kunci-rahasia-kantin'

# ---------------------------------------------------------------------
# [LANGKAH 1] KONEKSI DATABASE SQLITE
# Fungsi : Mengatur file database lokal (instance/kantin.db) & ORM db
# Aksi   : Tempel (paste) kode Langkah 1 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 2] MODEL TABEL MENU (1 Class = 1 Tabel di SQLite)
# Fungsi : Menentukan kolom id, nama, harga, kategori pada tabel Menu
# Aksi   : Tempel (paste) kode Langkah 2 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 3] BUAT FILE DATABASE & TABEL OTOMATIS
# Fungsi : Menciptakan file instance/kantin.db dan tabel dari Model
# Aksi   : Tempel (paste) kode Langkah 3 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 4] READ + SEARCH + URUTKAN + HITUNG TOTAL
# Fungsi : Mengambil semua menu dari SQLite untuk ditampilkan di HTML
# Aksi   : HAPUS 3 baris stub "@app.route('/')" di bawah ini, lalu GANTI
#          dengan kode Langkah 4! (Jangan sampai ada dua def index)
# ---------------------------------------------------------------------
@app.route('/')
def index():
    return render_template('index.html', menu_list=[], total=0, cari='', urut='baru')


# ---------------------------------------------------------------------
# [LANGKAH 5] CREATE (TAMBAH MENU BARU)
# Fungsi : Menerima data form POST /tambah lalu menyimpan ke SQLite
# Aksi   : Tempel (paste) kode Langkah 5 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 6] UPDATE (EDIT MENU)
# Fungsi : Menampilkan form edit.html (GET) & menyimpan perubahan (POST)
# Aksi   : Tempel (paste) kode Langkah 6 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# ---------------------------------------------------------------------
# [LANGKAH 7] DELETE (HAPUS MENU)
# Fungsi : Menghapus 1 menu berdasarkan ID lewat POST /hapus/<id>
# Aksi   : Tempel (paste) kode Langkah 7 tepat di bawah garis ini:
# ---------------------------------------------------------------------


# Bagian di bawah ini sudah siap — TIDAK PERLU DIUBAH
if __name__ == '__main__':
    app.run(debug=True, port=5000)
