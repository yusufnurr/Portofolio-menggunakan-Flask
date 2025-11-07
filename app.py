from flask import Flask, render_template, request, redirect, session, url_for, flash
from flask_mysqldb import MySQL
import os
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.secret_key = "pppp"

# === KONFIGURASI DATABASE ===
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = ''
app.config['MYSQL_DB'] = 'portofolio'
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

# === KONFIGURASI UPLOAD FOTO ===
app.config['UPLOAD_FOLDER'] = 'static/uploads'
app.config['ALLOWED_EXTENSIONS'] = {'png', 'jpg', 'jpeg', 'gif'}

mysql = MySQL(app)

# === CEK EKSTENSI FILE FOTO ===
def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in app.config['ALLOWED_EXTENSIONS']

# === LOGIN / LOGOUT ===
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST' and 'username' in request.form and 'password' in request.form:
        username = request.form['username']
        password = request.form['password']

        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE username=%s AND password=%s", (username, password))
        user = cur.fetchone()
        cur.close()

        if user:
            session['loggedin'] = True
            session['user_id'] = user['id']
            session['username'] = user['username']
            return redirect(url_for('admin'))
        else:
            flash('Username atau password salah!', 'danger')
            return redirect(url_for('login'))
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Anda telah logout.', 'info')
    return redirect(url_for('login'))


# === HALAMAN ADMIN ===
@app.route('/admin')
def admin():
    if 'loggedin' in session:
        cur = mysql.connection.cursor()
        cur.execute("SELECT * FROM users WHERE id=%s", (session['user_id'],))
        user = cur.fetchone()

        cur.execute("SELECT * FROM skills")
        skills = cur.fetchall()

        cur.execute("SELECT * FROM projects")
        projects = cur.fetchall()
        cur.close()

        return render_template('admin.html', user=user, skills=skills, projects=projects)
    return redirect(url_for('login'))


# === UPDATE PROFIL (NAMA, BIO, FOTO) ===
@app.route('/admin/update', methods=['POST'])
def update_user():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    name = request.form.get('name')
    bio = request.form.get('bio')
    photo = request.files.get('photo')

    cur = mysql.connection.cursor()
    cur.execute("SELECT photo FROM users WHERE id=%s", (session['user_id'],))
    old_user = cur.fetchone()

    if photo and allowed_file(photo.filename):
        filename = secure_filename(photo.filename)
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        photo.save(filepath)

        # Hapus foto lama jika ada
        if old_user and old_user['photo']:
            old_path = os.path.join(app.config['UPLOAD_FOLDER'], old_user['photo'])
            if os.path.exists(old_path):
                os.remove(old_path)

        cur.execute("""
            UPDATE users SET username=%s, bio=%s, photo=%s WHERE id=%s
        """, (name, bio, filename, session['user_id']))
    else:
        cur.execute("""
            UPDATE users SET username=%s, bio=%s WHERE id=%s
        """, (name, bio, session['user_id']))

    mysql.connection.commit()
    cur.close()
    flash('Profil berhasil diperbarui!', 'success')
    return redirect(url_for('admin'))


# === CRUD SKILLS ===
@app.route('/skills')
def skills():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM skills ORDER BY id DESC")
    skills = cur.fetchall()
    cur.close()
    return render_template('skills.html', skills=skills)

@app.route('/skills/add', methods=['POST'])
def add_skill():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    name = request.form['name']
    level = request.form['level']
    icon = request.form['icon']

    cur = mysql.connection.cursor()
    cur.execute("INSERT INTO skills (name, level, icon) VALUES (%s, %s, %s)", (name, level, icon))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('skills'))

@app.route('/skills/delete/<int:id>', methods=['POST'])
def delete_skill(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM skills WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    return redirect(url_for('skills'))

@app.route('/skills/edit/<int:id>', methods=['GET', 'POST'])
def edit_skill(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    if request.method == 'POST':
        name = request.form['name']
        level = request.form['level']
        icon = request.form['icon']

        cur.execute("""
            UPDATE skills SET name=%s, level=%s, icon=%s WHERE id=%s
        """, (name, level, icon, id))
        mysql.connection.commit()
        cur.close()
        flash('Skill berhasil diperbarui!', 'success')
        return redirect(url_for('skills'))

    cur.execute("SELECT * FROM skills WHERE id=%s", (id,))
    skill = cur.fetchone()
    cur.close()
    return render_template('edit_skill.html', skill=skill)





# === CRUD PROJECTS ===
@app.route('/projects')
def projects():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM projects ORDER BY id DESC")
    projects = cur.fetchall()
    cur.close()
    return render_template('projects.html', projects=projects)


@app.route('/projects/add', methods=['POST'])
def add_project():
    if 'user_id' not in session:
        return redirect(url_for('login'))

    title = request.form['title']
    description = request.form['description']
    image = request.form['image']
    link = request.form['link']

    cur = mysql.connection.cursor()
    cur.execute("""
        INSERT INTO projects (title, description, image, link)
        VALUES (%s, %s, %s, %s)
    """, (title, description, image, link))
    mysql.connection.commit()
    cur.close()
    flash('Project berhasil ditambahkan!', 'success')
    return redirect(url_for('projects'))


@app.route('/projects/delete/<int:id>', methods=['POST'])
def delete_project(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()
    cur.execute("DELETE FROM projects WHERE id=%s", (id,))
    mysql.connection.commit()
    cur.close()
    flash('Project berhasil dihapus!', 'warning')
    return redirect(url_for('projects'))


@app.route('/projects/edit/<int:id>', methods=['GET', 'POST'])
def edit_project(id):
    if 'user_id' not in session:
        return redirect(url_for('login'))

    cur = mysql.connection.cursor()

    if request.method == 'POST':
        title = request.form['title']
        description = request.form['description']
        image = request.form['image']
        link = request.form['link']

        cur.execute("""
            UPDATE projects SET title=%s, description=%s, image=%s, link=%s WHERE id=%s
        """, (title, description, image, link, id))
        mysql.connection.commit()
        cur.close()
        flash('Project berhasil diperbarui!', 'success')
        return redirect(url_for('projects'))

    cur.execute("SELECT * FROM projects WHERE id=%s", (id,))
    project = cur.fetchone()
    cur.close()
    return render_template('edit_project.html', project=project)


# === HALAMAN UTAMA (PUBLIK) ===
@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM users LIMIT 1")
    user = cur.fetchone()

    cur.execute("SELECT * FROM skills")
    skills = cur.fetchall()

    cur.execute("SELECT * FROM projects")
    projects = cur.fetchall()
    cur.close()

    return render_template('index.html', user=user, skills=skills, projects=projects)


# === MAIN ===
if __name__ == '__main__':
    if not os.path.exists(app.config['UPLOAD_FOLDER']):
        os.makedirs(app.config['UPLOAD_FOLDER'])
    app.run(debug=True)
