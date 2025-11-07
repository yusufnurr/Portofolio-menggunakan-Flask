Proyek Portfolio Pribadi - Flask & MySQL
Ini adalah proyek website portfolio pribadi yang dibuat untuk memenuhi tugas Responsi Pemrograman Web Praktik III. Proyek ini dibangun menggunakan Python dengan framework Flask dan terhubung ke database MySQL.

Website ini memiliki dua bagian utama:

Halaman Publik: Menampilkan profil, daftar skill, dan galeri proyek.
Panel Admin: Halaman dashboard yang dilindungi login untuk mengelola (CRUD) semua konten di halaman publik.
Fitur Utama
Halaman Publik: Menampilkan data profil, skill, dan proyek langsung dari database.
Login Admin: Otentikasi admin manual menggunakan Flask Session.
Manajemen Profil: Admin dapat mengubah nama, bio, dan foto profil.
CRUD Proyek: Admin dapat menambah, mengedit, dan menghapus data proyek (termasuk upload gambar).
CRUD Skill: Admin dapat menambah, mengedit, dan menghapus data skill (termasuk nama ikon Font Awesome).
Upload Gambar: Fungsionalitas untuk meng-upload foto profil dan gambar proyek ke server.
Teknologi yang Digunakan
Back-end: Python, Flask
Database: MySQL
Driver Database: flask-mysqldb (dijalankan dengan PyMySQL untuk kompatibilitas Windows)
Front-end: HTML5, Bootstrap 5, Font Awesome
Templating: Jinja2

Cara Menjalankan Aplikasi
1. Clone Repository
git clone https://github.com/username/portfolio-flask.git
cd portfolio-flask

2. Buat Virtual Environment dan Install Dependencies
python -m venv env
env\Scripts\activate       # untuk Windows
# source env/bin/activate  # untuk Linux/Mac

pip install -r requirements.txt

3. Konfigurasi Database

Buat database di MySQL dengan nama:

CREATE DATABASE portofolio;


Lalu buat tabel-tabel berikut (contoh):

CREATE TABLE users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    password VARCHAR(255),
    name VARCHAR(100),
    bio TEXT,
    photo VARCHAR(255)
);

CREATE TABLE skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    level VARCHAR(50),
    icon VARCHAR(100)
);

CREATE TABLE projects (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100),
    description TEXT,
    image VARCHAR(255),
    link VARCHAR(255)
);

4. Konfigurasi File app.py

Pastikan koneksi MySQL sesuai dengan konfigurasi lokal kamu:

app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'portofolio'

5. Jalankan Aplikasi
python app.py


Akses di browser:
👉 http://127.0.0.1:5000

6. Login Admin (opsional)

Buat akun admin di tabel users:

INSERT INTO users (username, password, name, bio, photo)
VALUES ('admin', 'admin', 'Yusuf', 'Mahasiswa Informatika yang suka ngoding', 'pp.jpg');


Login di:
👉 http://127.0.0.1:5000/login

<img width="1901" height="920" alt="Screenshot 2025-11-07 163254" src="https://github.com/user-attachments/assets/7ef6a0eb-1f5a-46ad-95bb-5bee065a9431" />
#Halaman home

<img width="1919" height="820" alt="Screenshot 2025-11-07 163336" src="https://github.com/user-attachments/assets/71d07f97-04d9-44b0-b51d-0bda1eb2ba76" />
#Halaman Admin
