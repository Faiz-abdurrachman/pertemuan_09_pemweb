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
# LIVE CODING PRAKTIKUM 09 - LANGKAH 1:
# Konfigurasi SQLite URI (dengan opsi DATABASE_URL Cloud) & db = SQLAlchemy(app)
# ====================================================================
# TULIS KODE LANGKAH 1 (KONFIGURASI SQLALCHEMY) DI SINI
# ====================================================================


# ====================================================================
# LIVE CODING PRAKTIKUM 09 - LANGKAH 2:
# Buat Model Kategori & Menu dengan Relasi 1-to-Many (ForeignKey)
# ====================================================================
# TULIS KODE LANGKAH 2 (MODEL & RELASI) DI SINI
# ====================================================================


# ====================================================================
# LIVE CODING PRAKTIKUM 09 - LANGKAH 3:
# Buat Fungsi seed_data_awal() & init_database() (db.create_all)
# ====================================================================
# TULIS KODE LANGKAH 3 (INIT DB & SEEDER) DI SINI
# ====================================================================


# ====================================================================
# HELPER VALIDASI RELASI KATEGORI (SUDAH DISEDIAKAN)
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
# ROUTE VIEW FRONTEND & EXTERNAL WEATHER API (LANJUTAN P07)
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
# LIVE CODING PRAKTIKUM 09 - LANGKAH 4:
# Buat Endpoint CRUD ORM (GET Kategori, POST, GET Detail, PUT, DELETE)
# ====================================================================
# TULIS KODE LANGKAH 4 (CRUD ORM) DI SINI
# ====================================================================


# ====================================================================
# LIVE CODING PRAKTIKUM 09 - LANGKAH 5:
# Buat Endpoint GET /api/menu dengan Search, Filter, Order By, Limit & Count
# ====================================================================
# TULIS KODE LANGKAH 5 (FILTERING & QUERY) DI SINI
# ====================================================================


if __name__ == '__main__':
    if 'init_database' in globals():
        init_database()
    print("Starter Kit Kantin Kampus P09 siap dijalankan di http://127.0.0.1:5000/")
    app.run(debug=True, port=5000)
