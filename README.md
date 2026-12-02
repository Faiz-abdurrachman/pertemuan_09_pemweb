# Solusi Referensi Praktikum 09: SQLite Simpel dengan Flask-SQLAlchemy ORM

Repositori ini adalah versi lengkap dari **Starter Kit Praktikum 09** setelah ketujuh langkah (top-to-bottom) selesai diisikan ke `app.py`.

## Ringkasan Langkah 1–7 di `app.py`
1. **Langkah 1 — Konfigurasi SQLite**: `app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kantin.db'` dan `db = SQLAlchemy(app)`
2. **Langkah 2 — Model Tabel**: `class Menu(db.Model)` (`id`, `nama`, `harga`, `kategori`)
3. **Langkah 3 — Auto Create DB**: `with app.app_context(): db.create_all()` menghasilkan `instance/kantin.db`
4. **Langkah 4 — READ + Search + Order + Count**: `Menu.query.filter(Menu.nama.contains(cari)).order_by(...)` + `Menu.query.count()`
5. **Langkah 5 — CREATE (`/tambah`)**: Tangkap `request.form`, `db.session.add()`, `db.session.commit()`, `flash()`, `redirect()`
6. **Langkah 6 — UPDATE (`/edit/<id>`)**: `db.get_or_404(Menu, id)`, ubah atribut, `db.session.commit()`
7. **Langkah 7 — DELETE (`/hapus/<id>`)**: `db.get_or_404(Menu, id)`, `db.session.delete()`, `db.session.commit()`

## Cara Menjalankan
```bash
python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python app.py
```
Buka `http://127.0.0.1:5000/` di browser.
