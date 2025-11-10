from flask import Flask
from flask_cors import CORS
from database import db, ma
from routes.usuarios import usuarios_bp
from routes.roles import roles_bp
from routes.propiedades import propiedades_bp
from routes.historial import historial_bp
from routes.finanzas import finanzas_bp
from routes.contratos import contratos_bp

app = Flask(__name__)
app.url_map.strict_slashes = False 
CORS(
    app
)

# Configuración MySQL
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:contrasena@localhost/testdb'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)
ma.init_app(app)

# Registro de blueprints
app.register_blueprint(usuarios_bp, url_prefix='/api/usuarios')
app.register_blueprint(roles_bp, url_prefix='/api/roles')
app.register_blueprint(propiedades_bp, url_prefix='/api/propiedades')
app.register_blueprint(historial_bp, url_prefix='/api/historial')
app.register_blueprint(finanzas_bp, url_prefix='/api/finanzas')
app.register_blueprint(contratos_bp, url_prefix='/api/contratos')


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)