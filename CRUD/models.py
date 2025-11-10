from database import db

class Rol(db.Model):
    __tablename__ = 'roles'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(50), nullable=False)

class Usuario(db.Model):
    __tablename__ = 'usuarios'
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(100), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    rol_id = db.Column(db.Integer, db.ForeignKey('roles.id'))

class Propiedad(db.Model):
    __tablename__ = 'propiedades'
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(100))
    direccion = db.Column(db.String(255))
    estado = db.Column(db.String(100))
    ciudad = db.Column(db.String(100))
    colonia = db.Column(db.String(100))
    precio = db.Column(db.Numeric(12,2))
    descripcion = db.Column(db.Text)
    disponibilidad = db.Column(db.Boolean, default=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))

class Documento(db.Model):
    __tablename__ = 'documentos'
    id = db.Column(db.Integer, primary_key=True)
    propiedad_id = db.Column(db.Integer, db.ForeignKey('propiedades.id'))
    nombre = db.Column(db.String(100))
    ruta = db.Column(db.String(255))

class Imagen(db.Model):
    __tablename__ = 'imagenes'
    id = db.Column(db.Integer, primary_key=True)
    propiedad_id = db.Column(db.Integer, db.ForeignKey('propiedades.id'))
    ruta = db.Column(db.String(255))
    descripcion = db.Column(db.String(255))

class Contrato(db.Model):
    __tablename__ = 'contratos'
    id = db.Column(db.Integer, primary_key=True)
    propiedad_id = db.Column(db.Integer, db.ForeignKey('propiedades.id'))
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    fecha_inicio = db.Column(db.Date)
    fecha_fin = db.Column(db.Date)
    monto = db.Column(db.Numeric(12,2))
    estado = db.Column(db.String(50))

class MovimientoFinanciero(db.Model):
    __tablename__ = 'movimientos_financieros'
    id = db.Column(db.Integer, primary_key=True)
    propiedad_id = db.Column(db.Integer, db.ForeignKey('propiedades.id'))
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    tipo = db.Column(db.Enum('ingreso', 'egreso'))
    concepto = db.Column(db.String(100))
    monto = db.Column(db.Numeric(12,2))
    fecha = db.Column(db.Date)

class HistorialModificacion(db.Model):
    __tablename__ = 'historial_modificaciones'
    id = db.Column(db.Integer, primary_key=True)
    propiedad_id = db.Column(db.Integer, db.ForeignKey('propiedades.id'))
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuarios.id'))
    descripcion = db.Column(db.Text)
    fecha = db.Column(db.DateTime)
