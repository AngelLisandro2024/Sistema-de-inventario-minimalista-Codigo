from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import sys
import webbrowser

# --- CONFIGURACIÓN PARA RUTAS EN EJECUTABLE ---
def get_resource_path(relative_path):
    """ Obtiene la ruta absoluta para recursos, funciona en dev y en PyInstaller """
    try:
        base_path = sys._MEIPASS
    except Exception:
        base_path = os.path.abspath(".")
    return os.path.join(base_path, relative_path)

app = Flask(__name__, 
            template_folder=get_resource_path('templates'),
            static_folder=get_resource_path('static'))

app.secret_key = "lisandro_vico_code_ultra_final_exe"

# --- BASE DE DATOS ---
# Usamos una ruta absoluta para que la DB se cree junto al .exe y no dentro de carpetas temporales
db_path = os.path.join(os.path.abspath(os.getcwd()), 'inventario.db')
app.config['SQLALCHEMY_DATABASE_URI'] = f'sqlite:///{db_path}'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)

# --- RUTAS ---
@app.route('/')
def index():
    productos = Producto.query.order_by(Producto.fecha_creacion.desc()).all()
    total_articulos = sum(p.stock for p in productos)
    valor_inventario = sum(p.precio * p.stock for p in productos)
    return render_template('index.html', 
                           productos=productos, 
                           total_articulos=total_articulos, 
                           valor_inventario=valor_inventario)

@app.route('/agregar', methods=['POST'])
def agregar():
    try:
        nombre = request.form.get('nombre').strip()
        precio = float(request.form.get('precio'))
        stock = int(request.form.get('stock'))
        db.session.add(Producto(nombre=nombre, precio=precio, stock=stock))
        db.session.commit()
        flash(f"'{nombre}' añadido con éxito.", "success")
    except:
        flash("Error en los datos ingresados.", "danger")
    return redirect(url_for('index'))

@app.route('/editar/<int:id>', methods=['POST'])
def editar(id):
    p = Producto.query.get_or_404(id)
    try:
        p.nombre = request.form.get('nombre')
        p.precio = float(request.form.get('precio'))
        p.stock = int(request.form.get('stock'))
        db.session.commit()
        flash("Producto actualizado.", "info")
    except:
        flash("Error al editar.", "danger")
    return redirect(url_for('index'))

@app.route('/eliminar/<int:id>')
def eliminar(id):
    p = Producto.query.get_or_404(id)
    db.session.delete(p)
    db.session.commit()
    return redirect(url_for('index'))

@app.route('/reporte')
def reporte():
    productos = Producto.query.all()
    valor = sum(p.precio * p.stock for p in productos)
    fecha = datetime.now().strftime('%d/%m/%Y %H:%M')
    return render_template('reporte_pdf.html', productos=productos, valor=valor, fecha=fecha)

# --- INICIO DEL SISTEMA ---
if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    
    # Abre el navegador automáticamente al ejecutar
    webbrowser.open("http://127.0.0.1:5000")
    
    # IMPORTANTE: debug=False para que el .exe funcione correctamente
    app.run(host='127.0.0.1', port=5000, debug=False)