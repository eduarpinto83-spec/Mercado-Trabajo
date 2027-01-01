from flask import Flask, render_template, request, redirect, url_for, session
import psycopg2
import os

app = Flask(__name__)
app.secret_key = 'mercado_trabajo_2026'

DATABASE_URL = os.environ.get('DATABASE_URL')

def get_db():
    conn = psycopg2.connect(DATABASE_URL, sslmode='require')
    return conn

def init_db():
    conn = get_db()
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS productos (
            id SERIAL PRIMARY KEY,
            nombre TEXT,
            precio TEXT,
            descripcion TEXT,
            telefono TEXT,
            estado TEXT DEFAULT 'pendiente'
        )
    ''')

    c.execute('''
        CREATE TABLE IF NOT EXISTS ofertas_trabajo (
            id SERIAL PRIMARY KEY,
            titulo TEXT,
            descripcion TEXT,
            zona TEXT,
            pago TEXT,
            telefono TEXT,
            estado TEXT DEFAULT 'pendiente'
        )
    ''')

    conn.commit()
    c.close()
    conn.close()

init_db()

@app.route('/')
def inicio():
    conn = get_db()
    c = conn.cursor()

    c.execute("SELECT * FROM productos WHERE estado='aprobado'")
    productos = c.fetchall()

    c.execute("SELECT * FROM ofertas_trabajo WHERE estado='aprobado'")
    ofertas = c.fetchall()

    c.close()
    conn.close()

    mensaje = session.pop('mensaje', None)

    return render_template('index.html', productos=productos, ofertas=ofertas, mensaje=mensaje)

@app.route('/agregar_producto', methods=['POST'])
def agregar_producto():
    nombre = request.form['nombre']
    precio = request.form['precio']
    descripcion = request.form['descripcion']
    telefono = request.form['telefono']

    conn = get_db()
    c = conn.cursor()
    c.execute("INSERT INTO productos (nombre, precio, descripcion, telefono, estado) VALUES (%s, %s, %s, %s, 'pendiente')",
              (nombre, precio, descripcion, telefono))
    conn.commit()
    c.close()
    conn.close()

    session['mensaje'] = '✅ ¡Producto enviado! Pendiente de aprobación.'
    return redirect(url_for('inicio'))

@app.route('/agregar_oferta', methods=['POST'])
def agregar_oferta():
    titulo = request.form['titulo']
    descripcion = request.form['descripcion']
    zona = request.form['zona']
    pago = request.form['pago']
    telefono = request.form['telefono']

    conn = get_db()
    c = conn.cursor()
    c.execute("INSERT INTO ofertas_trabajo (titulo, descripcion, zona, pago, telefono, estado) VALUES (%s, %s, %s, %s, %s, 'pendiente')",
              (titulo, descripcion, zona, pago, telefono))
    conn.commit()
    c.close()
    conn.close()

    session['mensaje'] = '✅ ¡Oferta enviada! Pendiente de aprobación.'
    return redirect(url_for('inicio'))

@app.route('/admin')
def admin():
    conn = get_db()
    c = conn.cursor()

    c.execute("SELECT * FROM productos WHERE estado='pendiente'")
    productos_pendientes = c.fetchall()

    c.execute("SELECT * FROM ofertas_trabajo WHERE estado='pendiente'")
    ofertas_pendientes = c.fetchall()

    c.close()
    conn.close()

    return render_template('admin.html', productos=productos_pendientes, ofertas=ofertas_pendientes)

@app.route('/aprobar_producto/<int:id>')
def aprobar_producto(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE productos SET estado='aprobado' WHERE id=%s", (id,))
    conn.commit()
    c.close()
    conn.close()
    return redirect(url_for('admin'))

@app.route('/rechazar_producto/<int:id>')
def rechazar_producto(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE productos SET estado='rechazado' WHERE id=%s", (id,))
    conn.commit()
    c.close()
    conn.close()
    return redirect(url_for('admin'))

@app.route('/aprobar_oferta/<int:id>')
def aprobar_oferta(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE ofertas_trabajo SET estado='aprobado' WHERE id=%s", (id,))
    conn.commit()
    c.close()
    conn.close()
    return redirect(url_for('admin'))

@app.route('/rechazar_oferta/<int:id>')
def rechazar_oferta(id):
    conn = get_db()
    c = conn.cursor()
    c.execute("UPDATE ofertas_trabajo SET estado='rechazado' WHERE id=%s", (id,))
    conn.commit()
    c.close()
    conn.close()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
