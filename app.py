from flask import Flask, render_template, request, redirect, session, flash
from models import db
from models.usuario import Usuario
from models.cliente import Cliente
from models.producto import Producto
from models.factura import Factura
from models.detalle import Detalle
from datetime import datetime
from decimal import Decimal

app = Flask(__name__)
app.config['SECRET_KEY'] = 'clave'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///facturacion.db'

db.init_app(app)

def init_db():
    with app.app_context():
        db.create_all()
        admin = Usuario.query.filter_by(email="admin@local").first()
        if not admin:
            u = Usuario(nombre="Admin", email="admin@local", rol="admin")
            u.set_password("admin")
            db.session.add(u)
            db.session.commit()

init_db()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/login', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        u = Usuario.query.filter_by(email=request.form['email']).first()
        if u and u.check_password(request.form['password']):
            session['uid'] = u.id
            return redirect('/')
        flash("Datos inválidos")
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

@app.route('/clientes')
def clientes():
    return render_template('clientes.html', clientes=Cliente.query.all())

@app.route('/clientes/nuevo', methods=['GET','POST'])
def clientes_nuevo():
    if request.method == 'POST':
        c = Cliente(
            nombre=request.form['nombre'],
            direccion=request.form['direccion'],
            telefono=request.form['telefono'],
            email=request.form['email']
        )
        db.session.add(c)
        db.session.commit()
        return redirect('/clientes')
    return render_template('cliente_form.html')

@app.route('/productos')
def productos():
    return render_template('productos.html', productos=Producto.query.all())

@app.route('/productos/nuevo', methods=['GET','POST'])
def productos_nuevo():
    if request.method == 'POST':
        p = Producto(
            nombre=request.form['nombre'],
            descripcion=request.form['descripcion'],
            precio=request.form['precio'],
            stock=request.form['stock']
        )
        db.session.add(p)
        db.session.commit()
        return redirect('/productos')
    return render_template('producto_form.html')

@app.route('/facturas')
def facturas():
    return render_template('facturas.html', facturas=Factura.query.all())

@app.route('/facturas/nueva', methods=['GET','POST'])
def factura_nueva():
    clientes = Cliente.query.all()
    productos = Producto.query.all()
    if request.method == 'POST':
        f = Factura(numero=request.form['numero'],
                    fecha=datetime.now(),
                    cliente_id=int(request.form['cliente_id']),
                    total=0)
        db.session.add(f); db.session.flush()
        total = 0
        for pid, cant in zip(request.form.getlist('producto_id'),
                             request.form.getlist('cantidad')):
            if pid and cant:
                p = Producto.query.get(int(pid)); c = int(cant)
                if p and c > 0 and p.stock >= c:
                    sub = p.precio * c
                    d = Detalle(factura_id=f.id, producto_id=p.id,
                                cantidad=c, precio_unitario=p.precio,
                                subtotal=sub)
                    db.session.add(d); p.stock -= c; total += sub
        f.total = total; db.session.commit()
        return redirect('/facturas')
    return render_template('factura_form.html',
                           clientes=clientes, productos=productos)

@app.route('/facturas/<int:id>')
def factura_ver(id):
    return render_template('factura_ver.html', f=Factura.query.get_or_404(id))

if __name__ == '__main__':
    app.run(debug=True)