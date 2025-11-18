from flask import Flask, request, render_template, redirect, url_for
import sqlite3
import os

app = Flask(__name__)
DATABASE = os.path.join(os.path.dirname(__file__), 'budiluhurr.db')


@app.route('/')
def home_page():
    return render_template('home.html')

@app.route('/home')
def home():
    return "Hello Universe!"

#FROM GET
@app.route('/cari')
def cari():
    #ambil dari url: ?q=nilaii
    query = request.args.get('q')
    return render_template('cari.html', query=query)

#FROM POST
@app.route('/form', methods=['GET', 'POST'])
def form():
    if request.method == 'POST':
        nama = request.form['nama']
        return render_template('output.html', nama=nama)
    return render_template('form.html')

#FORM HASIL PERKALIAN
@app.route('/perkalian', methods=['GET', 'POST'])
def perkalian():
    x=y=hasil=None
    if request.method == 'POST':
        x = int(request.form['x'])
        y = int(request.form['y'])
        hasil = x * y
    return render_template('kali.html', x=x, y=y, hasil=hasil)


#FORM REGISTRASI
@app.route('/registrasi', methods=['GET', 'POST'])
def form_registrasi():
    if request.method == 'POST':
        nama = request.form['nama']
        alamat = request.form['alamat']
        tempat_lahir = request.form['tempat_lahir']
        tanggal_lahir = request.form['tanggal_lahir']
        gender = request.form.get('gender')
        hobbies = request.form.getlist('hobby')
        catatan = request.form['catatan']
        prodi = request.form['prodi']

        return f"""
        <h2>Data Registrasi</h2>
        Nama: {nama}<br>
        Alamat: {alamat}<br>
        Tempat Lahir: {tempat_lahir}<br>
        Tanggal Lahir: {tanggal_lahir}<br>
        Jenis Kelamin: {gender}<br>
        Hobby: {', '.join(hobbies)}<br>
        Catatan: {catatan}<br>
        Program Studi: {prodi}
        """
    return render_template('registrasi.html')





#DISPLAY
@app.route('/display/')
def display_html():
    return """
    <html>
        <head><title>My Website</title></head>
        <body>
            <h1>Hello Universe!</h1>
            <p>Ini adalah paragra HTML</p>
        </body>
    </html>
    """

@app.route('/profile')
def profile():
    nim = "2412500809"
    nama = "Firliani Azzatun Wijiantika"
    fakultas = 'FTI'
    umur = 19
    status = "Jomblo"
    return f"""
    <html>
        <head>
            <title>Profile</title>
            <style>
                table {{
                    border-collapse: collapse;
                    width: 50%;
                    margin: 20px auto;
                }}
                th, td {{
                    border: 1px solid #999;
                    padding: 10px;
                    text-align: left;
                }}
                h1 {{
                    text-align: center;
                }}
            </style>
        </head>
        <body>
            <h1>MY Profile</h1>
            <table>
                <tr><th>NIM</th><td>{nim}</td></tr>
                <tr><th>Nama</th><td>{nama}</td></tr>
                <tr><th>Fakultas</th><td>{fakultas}</td></tr>
                <tr><th>Umur</th><td>{umur}</td></tr>
                <tr><th>Status</th><td>{status}</td></tr>
            </table>
        </body>
    </html>
    """

#paling baruuu
# Inisialisasi database (buat tabel jika belum ada)
#baruuu
def init_db():
    if not os.path.exists(DATABASE):
        conn = sqlite3.connect(DATABASE)
        cur = conn.cursor()
        cur.execute('''
            CREATE TABLE mahasiswa (
                nim TEXT PRIMARY KEY,
                nama TEXT NOT NULL,
                alamat TEXT NOT NULL
            );
        ''')
        cur.execute('''
            CREATE TABLE matkul (
                kode_matkul TEXT PRIMARY KEY,
                nama_matkul TEXT NOT NULL,
                sks INTEGER NOT NULL
            );
        ''')
        conn.commit()
        conn.close()
        print("Tabel mahasiswa & matkul berhasil dibuat.")
    else:
        print("Database sudah ada.")


# Fungsi bantu untuk koneksi dan row access
def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Supaya bisa pakai mhs['nim'], dll
    return conn

# READ – Halaman utama: daftar mahasiswa
@app.route('/mahasiswa')
def index():
    query = request.args.get('q', '')  # ambil parameter q dari URL
    conn = get_db_connection()
    if query:
        # cari berdasarkan nama atau NIM
        mhs = conn.execute("""
            SELECT * FROM mahasiswa
            WHERE nama LIKE ? OR nim LIKE ?
        """, ('%' + query + '%', '%' + query + '%')).fetchall()
    else:
        # tampilkan semua
        mhs = conn.execute("SELECT * FROM mahasiswa").fetchall()
    conn.close()
    return render_template('index.html', mhs=mhs)


# CREATE – Tambah data
@app.route('/add', methods=['GET', 'POST'])
def add():
    if request.method == 'POST':
        nim = request.form['nim']
        nama = request.form['nama']
        alamat = request.form['alamat']
        conn = get_db_connection()
        conn.execute("INSERT INTO mahasiswa (nim, nama, alamat) VALUES (?, ?, ?)", (nim, nama, alamat))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

# UPDATE – Edit data
@app.route('/edit/<nim>', methods=['GET', 'POST'])
def edit(nim):
    conn = get_db_connection()
    if request.method == 'POST':
        nama = request.form['nama']
        alamat = request.form['alamat']
        conn.execute("UPDATE mahasiswa SET nama=?, alamat=? WHERE nim=?", (nama, alamat, nim))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    else:
        mhs = conn.execute("SELECT * FROM mahasiswa WHERE nim=?", (nim,)).fetchone()
        conn.close()
        return render_template('edit.html', mhs=mhs)

# DELETE – Hapus data
@app.route('/delete/<nim>')
def delete(nim):
    conn = get_db_connection()
    conn.execute("DELETE FROM mahasiswa WHERE nim=?", (nim,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

# TAMPILKAN DATA MATKUL
@app.route('/matkul')
def daftar_matkul():
    conn = get_db_connection()
    query = request.args.get('q')

    if query:
        matkul = conn.execute("""
            SELECT * FROM matkul
            WHERE nama_matkul LIKE ? OR kode_matkul LIKE ?
        """, ('%' + query + '%', '%' + query + '%')).fetchall()
    else:
        matkul = conn.execute("SELECT * FROM matkul").fetchall()

    conn.close()
    return render_template('matkul.html', matkul=matkul)


# CREATE – Tambah Mata Kuliah
@app.route('/matkul/add', methods=['GET', 'POST'])
def add_matkul():
    if request.method == 'POST':
        kode = request.form['kode_matkul']
        nama = request.form['nama_matkul']
        sks = request.form['sks']
        conn = get_db_connection()
        conn.execute("INSERT INTO matkul (kode_matkul, nama_matkul, sks) VALUES (?, ?, ?)", (kode, nama, sks))
        conn.commit()
        conn.close()
        return redirect(url_for('daftar_matkul'))
    return render_template('add_matkul.html')

# UPDATE – Edit Mata Kuliah
@app.route('/matkul/edit/<kode_matkul>', methods=['GET', 'POST'])
def edit_matkul(kode_matkul):
    conn = get_db_connection()
    if request.method == 'POST':
        nama = request.form['nama_matkul']
        sks = request.form['sks']
        conn.execute("UPDATE matkul SET nama_matkul=?, sks=? WHERE kode_matkul=?", (nama, sks, kode_matkul))
        conn.commit()
        conn.close()
        return redirect(url_for('daftar_matkul'))
    else:
        mk = conn.execute("SELECT * FROM matkul WHERE kode_matkul=?", (kode_matkul,)).fetchone()
        conn.close()
        return render_template('edit_matkul.html', mk=mk)

# DELETE – Hapus Mata Kuliah
@app.route('/matkul/delete/<kode_matkul>')
def delete_matkul(kode_matkul):
    conn = get_db_connection()
    conn.execute("DELETE FROM matkul WHERE kode_matkul=?", (kode_matkul,))
    conn.commit()
    conn.close()
    return redirect(url_for('daftar_matkul'))


# Jalankan aplikasi
if __name__ == '__main__':
    init_db()
    app.run(debug=True)