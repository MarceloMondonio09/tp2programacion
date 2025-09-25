from . import db

class Producto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    descripcion = db.Column(db.String(200))
    precio = db.Column(db.Numeric(10,2))
    stock = db.Column(db.Integer)