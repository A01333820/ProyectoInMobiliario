from flask import Blueprint, request, jsonify
from database import db
from models import Contrato
from flask_cors import cross_origin

contratos_bp = Blueprint('contratos', __name__)


@contratos_bp.route('/', methods=['GET'])
def get_all():
    contratos = Contrato.query.all()
    data = [{"id": c.id, "propiedad_id": c.propiedad_id, "usuario_id": c.usuario_id, "fecha_inicio": c.fecha_inicio, "fecha_fin": c.fecha_fin, "monto": c.monto, "estado": c.estado} for c in contratos]
    return jsonify(data)

@contratos_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    c = Contrato.query.get_or_404(id)
    return jsonify({"id": c.id, "nombre": c.nombre})

@contratos_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo = Contrato(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Contrato creado"}), 201

@contratos_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    contrato = Contrato.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(contrato, key, value)
    db.session.commit()
    return jsonify({"mensaje": "Contrato actualizado"})

@contratos_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    contrato = Contrato.query.get_or_404(id)
    db.session.delete(contrato)
    db.session.commit()
    return jsonify({"mensaje": "Contrato eliminado"})
