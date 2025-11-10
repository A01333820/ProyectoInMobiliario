from flask import Blueprint, request, jsonify
from database import db
from models import Propiedad

propiedades_bp = Blueprint('propiedades', __name__)


@propiedades_bp.route('/', methods=['GET'])
def get_all():
    propiedades = Propiedad.query.all()
    data = [{"id": p.id, "titulo": p.titulo, "direccion": p.direccion, "estado": p.estado, "ciudad" : p.ciudad, "colonia" : p.colonia, "precio": p.precio, "descripcion": p.descripcion, "disponibilidad" : p.disponibilidad, "usuario_id": p.usuario_id } for p in propiedades]
    return jsonify(data)

@propiedades_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    p = Propiedad.query.get_or_404(id)
    return jsonify({"id": p.id, "nombre": p.nombre})

@propiedades_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo = Propiedad(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Propiedad creado"}), 201

@propiedades_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    propiedad = Propiedad.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(propiedad, key, value)
    db.session.commit()
    return jsonify({"mensaje": "Propiedad actualizado"})

@propiedades_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    propiedad = Propiedad.query.get_or_404(id)
    db.session.delete(propiedad)
    db.session.commit()
    return jsonify({"mensaje": "Propiedad eliminado"})
