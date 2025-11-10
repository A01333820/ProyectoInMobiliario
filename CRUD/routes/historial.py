from flask import Blueprint, request, jsonify
from database import db
from models import HistorialModificacion

historial_bp = Blueprint('historial', __name__)


@historial_bp.route('/', methods=['GET'])
def get_all():
    historial = HistorialModificacion.query.all()
    data = [{"id": h.id, "propiedad_id": h.propiedad_id, "usuario_id": h.usuario_id, "descripcion": h.descripcion, "fecha": h.fecha} for h in historial]    
    return jsonify(data)

@historial_bp.route('/<int:id>', methods=['GET'])
def get_by_id(id):
    h =HistorialModificacion.query.get_or_404(id)
    return jsonify({"id": h.id, "nombre": h.nombre})

@historial_bp.route('/', methods=['POST'])
def create():
    data = request.get_json()['data']
    nuevo =HistorialModificacion(**data)
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({"mensaje": "Historial creado"}), 201

@historial_bp.route('/<int:id>', methods=['PUT'])
def update(id):
    historial =HistorialModificacion.query.get_or_404(id)
    data = request.get_json()['data']
    for key, value in data.items():
        setattr(historial, key, value)
    db.session.commit()
    return jsonify({"mensaje": "Historial actualizado"})

@historial_bp.route('/<int:id>', methods=['DELETE'])
def delete(id):
    historial =HistorialModificacion.query.get_or_404(id)
    db.session.delete(historial)
    db.session.commit()
    return jsonify({"mensaje": "Historial eliminado"})
