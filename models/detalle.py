from . import db

class Detalle(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    factura_id = db.Column(db.Integer, db.ForeignKey('factura.id'))
    producto_id = db.Column(db.Integer, db.ForeignKey('producto.id'))
    cantidad = db.Column(db.Integer)
    precio_unitario = db.Column(db.Numeric(10,2))
    subtotal = db.Column(db.Numeric(10,2))

    producto = db.relationship("Producto", backref="detalles")