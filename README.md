# Starter Kit Praktikum 09: SQLite Simpel dengan Flask-SQLAlchemy ORM

Repositori **Starter Kit Praktikum 09 Pemrograman Web** berisi tampilan HTML & CSS Kantin Kampus (`base.html`, `index.html`, `edit.html`, `style.css`) yang sudah jadi sehingga kita bisa fokus penuh **mengetik manual SQLite ORM yang ringkas di `app.py` tanpa copy-paste**.

---

## Panduan Cepat Memulai (Langkah 00)

### 1. Clone Repositori & Masuk Folder
```bash
git clone https://github.com/Faiz-abdurrachman/pertemuan_09_pemweb.git praktikum-p09
cd praktikum-p09
code .
```

### 2. Buat & Aktifkan Virtual Environment
```bash
# Buat venv
python -m venv .venv

# Windows (PowerShell)
.venv\Scripts\Activate.ps1

# Windows (CMD)
.venv\Scripts\activate.bat

# macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependensi (Hanya 2 Paket!)
```bash
pip install -r requirements.txt
```
Paket yang terpasang hanyalah `Flask` dan `Flask-SQLAlchemy`.

### 4. Lengkapi 7 Langkah Singkat di `app.py`
Saat pertama kali dijalankan (`python app.py`), halaman utama sudah tampil rapi dengan tabel kosong (`Total: 0 Menu`). Lengkapi slot di `app.py` satu per satu secara manual:
1. **Langkah 1**: Konfigurasi `SQLALCHEMY_DATABASE_URI = 'sqlite:///kantin.db'` dan `db = SQLAlchemy(app)`.
2. **Langkah 2**: Buat class `Menu(db.Model)` (kolom `id`, `nama`, `harga`, `kategori`).
3. **Langkah 3**: Tambahkan `with app.app_context(): db.create_all()` sebelum `app.run(...)` agar file `instance/kantin.db` otomatis terbuat.
4. **Langkah 4**: Isi route `index()` dengan filter `.contains(cari)`, `.order_by(...)`, dan `Menu.query.count()`.
5. **Langkah 5**: Buat route `POST /tambah` dengan `db.session.add(...)` + `db.session.commit()`.
6. **Langkah 6**: Buat route `GET/POST /edit/<int:id>` dengan `db.get_or_404(Menu, id)` + `db.session.commit()`.
7. **Langkah 7**: Buat route `POST /hapus/<int:id>` dengan `db.session.delete(...)` + `db.session.commit()`.

### 5. Lihat Database Secara Visual
Pasang ekstensi **SQLite Viewer** (opsional) di VS Code, lalu klik file `instance/kantin.db` untuk melihat isi tabel `menu` secara langsung!
