from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
app.secret_key = 'kunci-rahasia-kantin'

# LANGKAH 1: Konfigurasi Database SQLite
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///kantin.db'
db = SQLAlchemy(app)


# LANGKAH 2: Model Tabel Menu (1 Class = 1 Tabel)
class Menu(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nama = db.Column(db.String(100), nullable=False)
    harga = db.Column(db.Integer, nullable=False)
    kategori = db.Column(db.String(50), default='Makanan')


# LANGKAH 4: READ + Search + Order By + Count
@app.route('/')
def index():
    cari = request.args.get('cari', '')
    urut = request.args.get('urut', 'baru')

    q = Menu.query.filter(Menu.nama.contains(cari))
    menu_list = q.order_by(Menu.harga.asc() if urut == 'murah' else Menu.id.desc()).all()
    return render_template('index.html', menu_list=menu_list, total=Menu.query.count(), cari=cari, urut=urut)


# LANGKAH 5: CREATE (Tambah Menu)
@app.route('/tambah', methods=['POST'])
def tambah():
    baru = Menu(
        nama=request.form['nama'],
        harga=int(request.form['harga']),
        kategori=request.form['kategori']
    )
    db.session.add(baru)
    db.session.commit()
    flash('Menu berhasil disimpan ke SQLite!', 'success')
    return redirect(url_for('index'))


# LANGKAH 6: UPDATE (Edit Menu)
@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    menu = db.get_or_404(Menu, id)
    if request.method == 'POST':
        menu.nama = request.form['nama']
        menu.harga = int(request.form['harga'])
        menu.kategori = request.form['kategori']
        db.session.commit()
        flash('Menu berhasil diperbarui!', 'success')
        return redirect(url_for('index'))
    return render_template('edit.html', menu=menu)


# LANGKAH 7: DELETE (Hapus Menu)
@app.route('/hapus/<int:id>', methods=['POST'])
def hapus(id):
    menu = db.get_or_404(Menu, id)
    db.session.delete(menu)
    db.session.commit()
    flash('Menu berhasil dihapus!', 'info')
    return redirect(url_for('index'))


# LANGKAH 3: Buat Database & Jalankan Server
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True, port=5000)
