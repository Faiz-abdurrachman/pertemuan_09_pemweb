# Solusi Referensi Praktikum 09: SQLite Simpel dengan Flask-SQLAlchemy ORM

Repositori ini adalah versi lengkap dari **Starter Kit Praktikum 09** setelah ketujuh langkah live coding selesai diketik manual di `app.py`.

## Ringkasan Fitur yang Dibangun (~40 Baris Inti di `app.py`)
- **Konfigurasi SQLite Lokal**: `app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kantin.db'`
- **Model Tabel**: `class Menu(db.Model)` dengan kolom `id`, `nama`, `harga`, `kategori`
- **Auto Create DB**: `with app.app_context(): db.create_all()` menghasilkan `instance/kantin.db`
- **READ + Search + Order + Count**: `Menu.query.filter(Menu.nama.contains(cari)).order_by(...)` dan `Menu.query.count()`
- **CREATE / UPDATE / DELETE**: Form SSR + `flash()` + PRG (`redirect(url_for('index'))`) memakai `db.session.add()`, `db.get_or_404()`, `db.session.delete()`, dan `db.session.commit()`.

## Cara Menjalankan
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Buka `http://127.0.0.1:5000/` di browser.
