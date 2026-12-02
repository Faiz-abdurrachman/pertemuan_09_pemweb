# Starter Kit Praktikum 09: Database SQLite dengan Flask-SQLAlchemy ORM

Selamat datang di repositori **Starter Kit Praktikum 09 Pemrograman Web**!
Repositori ini melanjutkan aplikasi **Kantin Kampus** dari Pertemuan 07 — menggantikan list data in-memory (`menu_kantin = [...]`) dengan **Database SQLite permanen menggunakan Flask-SQLAlchemy ORM**.

---

## Panduan Cepat Memulai (Bisa Mandiri Tanpa Mentor)

### 1. Kloning Repositori & Masuk Folder
```bash
git clone https://github.com/Faiz-abdurrachman/pertemuan_09_pemweb.git praktikum-p09
cd praktikum-p09
code .
```

### 2. Buat & Aktifkan Virtual Environment
```bash
# Buat venv
python -m venv .venv

# Aktifkan di Windows (PowerShell / CMD)
.venv\Scripts\activate

# Aktifkan di macOS / Linux
source .venv/bin/activate
```

### 3. Install Dependensi
```bash
pip install -r requirements.txt
```
Dependensi utama meliputi `Flask`, `Flask-SQLAlchemy`, `requests`, dan `python-dotenv`.

### 4. Lengkapi 5 Slot Live Coding di `app.py`
Buka file `app.py` di VS Code dan lengkapi sesuai urutan modul P09:
1. **Langkah 1 (Baris 21)**: Konfigurasi `SQLALCHEMY_DATABASE_URI` (`sqlite:///kantin.db`) & `db = SQLAlchemy(app)`.
2. **Langkah 2 (Baris 29)**: Membuat Model `Kategori` & `Menu` beserta relasi 1-to-Many (`ForeignKey` & `relationship`).
3. **Langkah 3 (Baris 37)**: Fungsi `seed_data_awal()` & `init_database()` (`db.create_all()`).
4. **Langkah 4 (Baris 101)**: Endpoint CRUD ORM (`GET /api/kategori`, `POST`, `GET /api/menu/<id>`, `PUT`, `DELETE`).
5. **Langkah 5 (Baris 109)**: Endpoint Query Lanjutan `GET /api/menu` (`search`, `kategori_id`, `sort`, `limit`, dan `.count()`).

### 5. Membuat Tabel Database Secara Manual (Python Shell)
Kamu juga bisa menguji pembuatan tabel SQLite langsung dari terminal Python:
```bash
python -c "from app import app, db; app.app_context().push(); db.create_all(); print('Database created!')"
```
Setelah itu, pasang ekstensi **SQLite Viewer** di VS Code (opsional, 1-klik) lalu buka file `instance/kantin.db` untuk melihat tabel dan baris data secara visual!

### 6. Jalankan Server Flask
```bash
python app.py
```
Buka **`http://127.0.0.1:5000/`** di peramban web. Coba tambah menu baru, matikan server (`Ctrl+C`), lalu nyalakan lagi (`python app.py`) — datamu sekarang tetap tersimpan permanen!

---

## Wawasan Cloud: Pindah ke Supabase PostgreSQL (1 Baris Config)

Jika proyek ini akan di-deploy ke **Vercel / Render / Railway** (di mana file SQLite lokal tidak permanen):
1. Install driver PostgreSQL: `pip install psycopg2-binary`
2. Salin `.env.example` menjadi `.env`.
3. Ambil connection string **Session Pooler (IPv4)** dari dashboard Supabase kamu lalu isi `DATABASE_URL` di `.env`.
4. Jalankan ulang `python app.py` — SQLAlchemy otomatis membuat tabel dan menyimpan data di cloud Supabase tanpa mengubah kode Model maupun CRUD!
