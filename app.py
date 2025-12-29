from flask import Flask, render_template, request, redirect, url_for
from werkzeug.security import generate_password_hash
import sqlite3

app = Flask(__name__)

# --- LANGKAH 1: Inisialisasi Database dengan Kolom Password ---
def init_db():
    with sqlite3.connect('database.db') as conn:
        # Menambahkan kolom 'password' di akhir tabel
        conn.execute('''
            CREATE TABLE IF NOT EXISTS PARTICIPANTS (
                name TEXT, 
                email TEXT, 
                city TEXT, 
                country TEXT, 
                phone TEXT, 
                password TEXT
            )
        ''')
        conn.commit()

# Jalankan inisialisasi tabel
init_db()

# --- LANGKAH 2: Route Halaman Utama ---
@app.route('/')
@app.route('/home')
def index():
    return render_template('index.html')

# --- LANGKAH 3: Route Join (Menangani POST & GET) ---
@app.route('/join', methods=['GET', 'POST'])
def join():
    if request.method == 'POST':
        # Mengambil data dari form (Sesuai materi Flask HTTP Methods)
        name = request.form['name']
        email = request.form['email']
        city = request.form['city']
        country = request.form['country']
        phone = request.form['phone']
        raw_password = request.form['password']
        
        # Keamanan: Mengubah password menjadi hash sebelum disimpan
        hashed_password = generate_password_hash(raw_password)
        
        # Menyimpan data ke database
        with sqlite3.connect("database.db") as users:
            cursor = users.cursor()
            cursor.execute("""
                INSERT INTO PARTICIPANTS (name, email, city, country, phone, password) 
                VALUES (?,?,?,?,?,?)
            """, (name, email, city, country, phone, hashed_password))
            users.commit()
        
        # Setelah POST berhasil, redirect ke halaman list peserta
        return redirect(url_for('participants'))
    
    # Jika method GET, tampilkan form join.html
    return render_template('join.html')

# --- LANGKAH 4: Route Menampilkan Data ---
@app.route('/participants')
def participants():
    connect = sqlite3.connect('database.db')
    cursor = connect.cursor()
    cursor.execute('SELECT * FROM PARTICIPANTS')
    data = cursor.fetchall()
    return render_template("participants.html", data=data)

if __name__ == '__main__':
    # Debug=True mempermudah pelacakan error saat pengembangan
    app.run(debug=True)