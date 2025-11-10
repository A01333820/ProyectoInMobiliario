from flask import Blueprint, request, jsonify
from database import db
from models import Rol

roles_bp = Blueprint('roles', __name__)

@roles_bp.route('/', methods=['GET'])
def get_all():
    roles = Rol.query.all()
    data = [{"id": r.id, "nombre": r.nombre} for r in roles]
    return jsonify(data)

@roles_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    r = Rol.query.get_or_404(id)
    return jsonify({"id": r.id, "nombre": r.nombre})

@roles_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo = Rol(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "rol creado"}), 201

@roles_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    usuario = Rol.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(usuario, key, value)
    db.session.commit()
    return jsonify({"mensaje": "rol actualizado"})

@roles_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    usuario = Rol.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return jsonify({"mensaje": "rol eliminado"})
