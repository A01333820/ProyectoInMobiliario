from flask import Blueprint, request, jsonify
from database import db
from models import MovimientoFinanciero

finanzas_bp = Blueprint('finanzas', __name__)


@finanzas_bp.route('/', methods=['GET'])
def get_all():
    finanzas = MovimientoFinanciero.query.all()
    data = [{"id": f.id, "tipo": f.tipo, "monto": f.monto, "fecha": f.fecha, "usuario_id": f.usuario_id, "propiedad_id": f.propiedad_id, "concepto": f.concepto} for f in finanzas]
    return jsonify(data)

@finanzas_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    f = MovimientoFinanciero.query.get_or_404(id)
    return jsonify({"id": f.id, "nombre": f.nombre})

@finanzas_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo = MovimientoFinanciero(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "movimiento creado"}), 201

@finanzas_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    movimiento = MovimientoFinanciero.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(movimiento, key, value)
    db.session.commit()
    return jsonify({"mensaje": "movimiento actualizado"})

@finanzas_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    movimiento = MovimientoFinanciero.query.get_or_404(id)
    db.session.delete(movimiento)
    db.session.commit()
    return jsonify({"mensaje": "movimiento eliminado"})
