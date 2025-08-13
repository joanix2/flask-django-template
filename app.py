from flask import Flask
from flask_jwt_extended import JWTManager
from src.mongo_service import MongoService
from src.blueprints.oauth import users_bp
# from src.routes.tags import tags_bp

app = Flask(__name__)
app.config.from_object("config.Config")

# Démarrage des services
JWTManager(app)
MongoService(app)

# Enregistrer le Blueprint
app.register_blueprint(users_bp)

    
if __name__ == '__main__':
    # Par défaut, Flask écoute sur le port 5000
    app.run(host='0.0.0.0', port=5000, debug=True)