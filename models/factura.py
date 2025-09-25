from . import db
from datetime import datetime

class Factura(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    numero = db.Column(db.String(20), unique=True)
    fecha = db.Column(db.DateTime, default=datetime.now)
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'))
    total = db.Column(db.Numeric(10,2))

    detalles = db.relationship("Detalle", backref="factura", lazy=True)