import os
from datetime import datetime, timezone
from dotenv import load_dotenv
from flask import Flask, render_template, request, jsonify
from flask_sqlalchemy import SQLAlchemy

try:
    import requests
except ImportError:
    requests = None

load_dotenv()

app = Flask(__name__)


# ====================================================================
# LANGKAH 1: KONFIGURASI DATABASE SQLITE & SQLALCHEMY ORM
# ====================================================================
database_url = os.getenv('DATABASE_URL', 'sqlite:///kantin.db')
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
# ====================================================================


# ====================================================================
# LANGKAH 2: MEMBUAT MODEL & RELASI 2 TABEL (KATEGORI <-> MENU)
# ====================================================================
class Kategori(db.Model):
    """Tabel induk kategori menu (Relasi 1-to-Many ke tabel Menu)."""
    __tablename__ = 'kategori'

    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(50), unique=True, nullable=False)
    deskripsi = db.Column(db.String(150), default='')

    menus = db.relationship(
        'Menu',
        back_populates='kategori_rel',
        lazy=True,
        cascade='all, delete-orphan'
    )

    def to_dict(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "deskripsi": self.deskripsi,
            "jumlah_menu": len(self.menus)
        }


class Menu(db.Model):
    """Tabel menu kantin yang berelasi ke tabel Kategori via ForeignKey."""
    __tablename__ = 'menu'

    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    stok = db.Column(db.Integer, nullable=False, default=0)
    kategori_id = db.Column(db.Integer, db.ForeignKey('kategori.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=lambda: datetime.now(timezone.utc))

    kategori_rel = db.relationship('Kategori', back_populates='menus')

    def to_dict(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "harga": self.harga,
            "stok": self.stok,
            "kategori_id": self.kategori_id,
            "kategori": self.kategori_rel.nama if self.kategori_rel else "Umum",
            "created_at": self.created_at.isoformat() if self.created_at else None
        }
# ====================================================================


# ====================================================================
# LANGKAH 3: INISIALISASI TABEL & AUTO-SEED DATA AWAL
# ====================================================================
def seed_data_awal():
    """Mengisi kategori & menu contoh satu kali jika tabel masih kosong."""
    if Kategori.query.count() > 0:
        return

    makanan = Kategori(nama="Makanan", deskripsi="Hidangan utama dan makanan berat")
    minuman = Kategori(nama="Minuman", deskripsi="Minuman dingin dan hangat")
    camilan = Kategori(nama="Camilan", deskripsi="Snack ringan pengganjal lapar")
    db.session.add_all([makanan, minuman, camilan])
    db.session.flush()

    menu_awal = [
        Menu(nama="Nasi Goreng Spesial", harga=15000, stok=20, kategori_id=makanan.id),
        Menu(nama="Mie Ayam Bakso", harga=13000, stok=15, kategori_id=makanan.id),
        Menu(nama="Es Teh Manis Jumbo", harga=5000, stok=50, kategori_id=minuman.id),
        Menu(nama="Risoles Mayo", harga=4000, stok=8, kategori_id=camilan.id),
    ]
    db.session.add_all(menu_awal)
    db.session.commit()


def init_database():
    """Membuat seluruh tabel SQLAlchemy di database dan mengisi data awal."""
    with app.app_context():
        db.create_all()
        seed_data_awal()
# ====================================================================


# ====================================================================
# HELPER VALIDASI INPUT & RELASI KATEGORI
# ====================================================================
def resolve_kategori(data):
    """Mencari objek Kategori dari kategori_id atau nama kategori."""
    kategori_id = data.get('kategori_id')
    if kategori_id is not None:
        try:
            kat_id_int = int(kategori_id)
        except (TypeError, ValueError):
            return None
        return db.session.get(Kategori, kat_id_int)

    nama_kategori = data.get('kategori')
    if isinstance(nama_kategori, str) and nama_kategori.strip():
        return Kategori.query.filter(Kategori.nama.ilike(nama_kategori.strip())).first()
    return None


# ====================================================================
# ROUTE VIEW FRONTEND & EXTERNAL WEATHER API (DARI P07)
# ====================================================================
@app.route('/')
@app.route('/dashboard')
def dashboard():
    return render_template('index.html')


@app.route('/api/cuaca-kampus', methods=['GET'])
def get_cuaca_kampus():
    """Mengambil cuaca real-time Yogyakarta dari Open-Meteo API."""
    url = "https://api.open-meteo.com/v1/forecast?latitude=-7.8014&longitude=110.3647&current_weather=true&timezone=Asia%2FBangkok"
    try:
        if requests is None:
            raise RuntimeError("Library requests belum terpasang")
        res = requests.get(url, timeout=5)
        res.raise_for_status()
        current = res.json().get("current_weather", {})
        suhu = current.get("temperature", 28.0)

        if suhu >= 30.0:
            saran = "Cuaca terik! Rekomendasi: Es Teh Manis Jumbo segar!"
        elif suhu <= 25.0:
            saran = "Cuaca sejuk / gerimis! Rekomendasi: Mie Ayam Bakso Kuah!"
        else:
            saran = "Cuaca nyaman bersahabat! Semua menu kantin siap dinikmati."

        return jsonify({"status": "success", "suhu_celcius": suhu, "rekomendasi_menu": saran}), 200
    except Exception:
        return jsonify({
            "status": "fallback",
            "suhu_celcius": 28.5,
            "rekomendasi_menu": "Cuaca nyaman! Es Teh Manis Jumbo selalu jadi pilihan aman."
        }), 200


# ====================================================================
# LANGKAH 4: OPERASI CRUD ORM (KATEGORI, CREATE, READ DETAIL, UPDATE, DELETE)
# ====================================================================
@app.route('/api/kategori', methods=['GET'])
def get_all_kategori():
    """Mengembalikan seluruh kategori beserta jumlah menu pada relasinya."""
    kategori_list = Kategori.query.order_by(Kategori.id.asc()).all()
    return jsonify({
        "status": "success",
        "total": len(kategori_list),
        "data": [k.to_dict() for k in kategori_list]
    }), 200


@app.route('/api/menu', methods=['POST'])
def tambah_menu():
    """CREATE: Menambah menu baru ke database menggunakan db.session.add & commit."""
    data = request.get_json()
    if not data:
        return jsonify({"status": "error", "pesan": "Body JSON wajib ada!"}), 400

    nama = data.get('nama', '').strip() if isinstance(data.get('nama'), str) else ''
    harga = data.get('harga')
    stok = data.get('stok', 0)

    if not nama or not isinstance(harga, (int, float)) or harga <= 0:
        return jsonify({"status": "error", "pesan": "Nama wajib diisi & harga harus > 0!"}), 400

    if not isinstance(stok, int) or stok < 0:
        return jsonify({"status": "error", "pesan": "Stok tidak boleh bernilai negatif!"}), 400

    kategori = resolve_kategori(data)
    if not kategori:
        return jsonify({"status": "error", "pesan": "Kategori tidak valid atau tidak ditemukan di database!"}), 400

    try:
        menu_baru = Menu(
            nama=nama,
            harga=int(harga),
            stok=int(stok),
            kategori_id=kategori.id
        )
        db.session.add(menu_baru)
        db.session.commit()
        return jsonify({
            "status": "success",
            "pesan": f"Menu '{nama}' tersimpan permanen di database!",
            "data": menu_baru.to_dict()
        }), 201
    except Exception as err:
        db.session.rollback()
        return jsonify({"status": "error", "pesan": f"Gagal menyimpan ke DB: {str(err)}"}), 500


@app.route('/api/menu/<int:item_id>', methods=['GET'])
def get_menu_by_id(item_id):
    """READ DETAIL: Mengambil 1 baris menu berdasarkan Primary Key ID."""
    item = db.session.get(Menu, item_id)
    if not item:
        return jsonify({"status": "error", "pesan": f"Menu ID {item_id} tidak ditemukan!"}), 404
    return jsonify({"status": "success", "data": item.to_dict()}), 200


@app.route('/api/menu/<int:item_id>', methods=['PUT'])
def update_menu(item_id):
    """UPDATE: Mengubah field objek Menu lalu menyimpan permanen dengan commit()."""
    item = db.session.get(Menu, item_id)
    if not item:
        return jsonify({"status": "error", "pesan": f"Menu ID {item_id} tidak ditemukan!"}), 404

    data = request.get_json() or {}
    if 'nama' in data and isinstance(data['nama'], str) and data['nama'].strip():
        item.nama = data['nama'].strip()

    if 'harga' in data:
        if not isinstance(data['harga'], (int, float)) or data['harga'] <= 0:
            return jsonify({"status": "error", "pesan": "Harga harus > 0!"}), 400
        item.harga = int(data['harga'])

    if 'stok' in data:
        if not isinstance(data['stok'], int) or data['stok'] < 0:
            return jsonify({"status": "error", "pesan": "Stok tidak boleh negatif!"}), 400
        item.stok = int(data['stok'])

    if 'kategori_id' in data or 'kategori' in data:
        kategori = resolve_kategori(data)
        if not kategori:
            return jsonify({"status": "error", "pesan": "Kategori tidak ditemukan di database!"}), 400
        item.kategori_id = kategori.id

    db.session.commit()
    return jsonify({
        "status": "success",
        "pesan": f"Menu '{item.nama}' berhasil diperbarui!",
        "data": item.to_dict()
    }), 200


@app.route('/api/menu/<int:item_id>', methods=['DELETE'])
def hapus_menu(item_id):
    """DELETE: Menghapus objek Menu dari session lalu commit() ke database."""
    item = db.session.get(Menu, item_id)
    if not item:
        return jsonify({"status": "error", "pesan": f"Menu ID {item_id} tidak ditemukan!"}), 404

    nama_menu = item.nama
    db.session.delete(item)
    db.session.commit()
    return jsonify({"status": "success", "pesan": f"Menu '{nama_menu}' dihapus permanen dari database!"}), 200
# ====================================================================


# ====================================================================
# LANGKAH 5: FILTERING & QUERY ORM (SEARCH, FILTER, ORDER_BY, LIMIT, COUNT)
# ====================================================================
@app.route('/api/menu', methods=['GET'])
def get_all_menu():
    """READ & QUERY: Mengambil daftar menu dengan search, filter kategori, sort, limit, dan count."""
    search = request.args.get('search', '').strip()
    kategori_id = request.args.get('kategori_id', type=int)
    sort_by = request.args.get('sort', 'terbaru')
    limit = request.args.get('limit', type=int)

    query = Menu.query

    # 1. Pencarian nama menu (case-insensitive LIKE / ilike)
    if search:
        query = query.filter(Menu.nama.ilike(f"%{search}%"))

    # 2. Filter berdasarkan relasi kategori_id
    if kategori_id:
        query = query.filter_by(kategori_id=kategori_id)

    # 3. Pengurutan (order_by)
    sort_map = {
        'termurah': Menu.harga.asc(),
        'termahal': Menu.harga.desc(),
        'nama': Menu.nama.asc(),
        'stok_sedikit': Menu.stok.asc(),
        'terbaru': Menu.id.desc()
    }
    order_clause = sort_map.get(sort_by, Menu.id.desc())
    query = query.order_by(order_clause)

    # 4. Batas jumlah baris (limit)
    if limit and limit > 0:
        query = query.limit(limit)

    hasil_menu = query.all()

    # 5. Agregasi statistik menggunakan .count()
    engine_label = "PostgreSQL (Cloud)" if "postgresql" in app.config['SQLALCHEMY_DATABASE_URI'] else "SQLite (Lokal)"
    statistik = {
        "total_semua_menu": Menu.query.count(),
        "total_kategori": Kategori.query.count(),
        "stok_menipis": Menu.query.filter(Menu.stok < 10).count(),
        "database_engine": engine_label
    }

    return jsonify({
        "status": "success",
        "total_ditampilkan": len(hasil_menu),
        "statistik": statistik,
        "data": [item.to_dict() for item in hasil_menu]
    }), 200
# ====================================================================


if __name__ == '__main__':
    init_database()
    print("Server Kantin Kampus P09 (SQLite + SQLAlchemy ORM) aktif di http://127.0.0.1:5000/")
    app.run(debug=True, port=5000)
