from flask import Flask, render_template, request, redirect, url_for
import sqlite3
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, 'templates')
DB_PATH = os.path.join(BASE_DIR, 'productos.db')

app = Flask(__name__, template_folder=TEMPLATE_DIR)

def init_db():
    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            precio TEXT,
            descripcion TEXT
        )
    ''')
    conn.commit()
    conn.close()

init_db()

@app.route('/')
def inicio():
    print("===== DEBUG =====")
    print("BASE_DIR:", BASE_DIR)
    print("TEMPLATE_DIR:", TEMPLATE_DIR)
    print("Existe:", os.path.exists(TEMPLATE_DIR))
    print("BASE:", os.listdir(BASE_DIR))
    if os.path.exists(TEMPLATE_DIR):
        print("TEMPLATES:", os.listdir(TEMPLATE_DIR))
    print("=================")

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("SELECT * FROM productos")
    productos = c.fetchall()
    conn.close()

    return render_template('index.html', productos=productos)

@app.route('/agregar', methods=['POST'])
def agregar():
    nombre = request.form['nombre']
    precio = request.form['precio']
    descripcion = request.form['descripcion']

    conn = sqlite3.connect(DB_PATH)
    c = conn.cursor()
    c.execute("INSERT INTO productos (nombre, precio, descripcion) VALUES (?, ?, ?)",
              (nombre, precio, descripcion))
    conn.commit()
    conn.close()

    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=False)
