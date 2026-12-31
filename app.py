from flask import Flask, render_template, request, redirect, url_for
import sqlite3

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect('mercado.db')
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            nombre TEXT,
            precio TEXT,
            descripcion TEXT,
            telefono TEXT
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS trabajos (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            tipo TEXT,
            nombre TEXT,
            detalle TEXT,
            categoria TEXT,
            telefono TEXT
        )
    ''')

    conn.commit()
    conn.close()

init_db()

@app.route('/')
def inicio():
    conn = sqlite3.connect('mercado.db')
    c = conn.cursor()

    c.execute("SELECT * FROM productos")
    productos = c.fetchall()

    c.execute("SELECT * FROM trabajos")
    trabajos = c.fetchall()

    conn.close()

    return render_template('index.html', productos=productos, trabajos=trabajos)

@app.route('/agregar_producto', methods=['POST'])
def agregar_producto():
    nombre = request.form['nombre']
    precio = request.form['precio']
    descripcion = request.form['descripcion']
    telefono = request.form['telefono']

    conn = sqlite3.connect('mercado.db')
    c = conn.cursor()
    c.execute("INSERT INTO productos (nombre, precio, descripcion, telefono) VALUES (?, ?, ?, ?)",
              (nombre, precio, descripcion, telefono))
    conn.commit()
    conn.close()

    return redirect(url_for('inicio'))

@app.route('/agregar_trabajo', methods=['POST'])
def agregar_trabajo():
    tipo = request.form['tipo']
    nombre = request.form['nombre']
    detalle = request.form['detalle']
    categoria = request.form['categoria']
    telefono = request.form['telefono']

    conn = sqlite3.connect('mercado.db')
    c = conn.cursor()
    c.execute("INSERT INTO trabajos (tipo, nombre, detalle, categoria, telefono) VALUES (?, ?, ?, ?, ?)",
              (tipo, nombre, detalle, categoria, telefono))
    conn.commit()
    conn.close()

    return redirect(url_for('inicio'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
