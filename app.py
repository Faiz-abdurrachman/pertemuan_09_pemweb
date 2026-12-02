from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'kunci-rahasia-kantin'

# LANGKAH 1: Konfigurasi Database SQLite


# LANGKAH 2: Model Tabel Menu (1 Class = 1 Tabel)


# LANGKAH 4: READ + Search + Order By + Count
@app.route('/')
def index():
    return render_template('index.html', menu_list=[], total=0, cari='', urut='baru')


# LANGKAH 5: CREATE (Tambah Menu)


# LANGKAH 6: UPDATE (Edit Menu)


# LANGKAH 7: DELETE (Hapus Menu)


# LANGKAH 3: Buat Database & Jalankan Server
if __name__ == '__main__':
    app.run(debug=True, port=5000)
