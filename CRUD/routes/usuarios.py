from flask import Blueprint, request, jsonify
from database import db
from models import Usuario

usuarios_bp = Blueprint('usuarios', __name__)


@usuarios_bp.route('/', methods=['GET'])
def get_all():
    usuarios = Usuario.query.all()
    data = [{"id": u.id, "nombre": u.nombre, "email": u.email, "password": u.password, "rol_id": u.rol_id} for u in usuarios]
    return jsonify(data)

@usuarios_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    u = Usuario.query.get_or_404(id)
    return jsonify({"id": u.id, "nombre": u.nombre})

@usuarios_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo = Usuario(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Usuario creado"}), 201

@usuarios_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    usuario = Usuario.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(usuario, key, value)
    db.session.commit()
    return jsonify({"mensaje": "Usuario actualizado"})

@usuarios_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    usuario = Usuario.query.get_or_404(id)
    db.session.delete(usuario)
    db.session.commit()
    return jsonify({"mensaje": "Usuario eliminado"})
