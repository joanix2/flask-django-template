import pytest
from flask import Flask
from flask_jwt_extended import JWTManager
from werkzeug.security import generate_password_hash
from src.blueprints.oauth import users_bp
from src.mongo_service import MongoService
import os
import json

@pytest.fixture
def app():
    """Fixture pour créer une application Flask de test."""
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'my-secret'
    app.config['JWT_SECRET_KEY'] = 'my-jwt-secret'
    JWTManager(app)
    
    # Configuration de test pour MongoDB
    app.config["MONGO_URI"] = "mongodb://localhost:27017/"
    app.config["MONGO_USER"] = "admin"
    app.config["MONGO_PASSWORD"] = "secretpassword"
    app.config["MONGO_DB_NAME"] = "mongodb-instance"

    # Initialiser le service MongoDB
    mongo_service = MongoService(app)
    app.register_blueprint(users_bp)
    return app

@pytest.fixture
def client(app):
    """Fixture pour créer un client de test."""
    return app.test_client()

@pytest.fixture
def mongo_service():
    """Fixture pour accéder au service MongoDB."""
    return MongoService()

@pytest.fixture
def cleanup_users(app):
    """Fixture pour nettoyer la collection users après chaque test."""
    yield
    app.db.users.delete_many({})  # Utilise la base de données configurée dans l'app

def test_signup_success(client, cleanup_users):
    """Test: création réussie d'un nouvel utilisateur."""
    response = client.post('/signup',
                         data=json.dumps({'username': 'testuser', 'password': 'testpass'}),
                         content_type='application/json')
    
    assert response.status_code == 201
    assert 'message' in response.json
    assert 'Utilisateur créé avec succès' in response.json['message']

def test_signup_duplicate_user(client, cleanup_users):
    """Test: tentative de création d'un utilisateur avec un nom déjà existant."""
    # Créer le premier utilisateur
    client.post('/signup',
                data=json.dumps({'username': 'testuser', 'password': 'testpass'}),
                content_type='application/json')
    
    # Tenter de créer un utilisateur avec le même nom
    response = client.post('/signup',
                         data=json.dumps({'username': 'testuser', 'password': 'testpass2'}),
                         content_type='application/json')
    
    assert response.status_code == 400
    assert 'error' in response.json
    assert 'Nom d\'utilisateur déjà pris' in response.json['error']

def test_login_success(client, cleanup_users):
    """Test: connexion réussie avec un utilisateur existant."""
    # Créer un utilisateur
    client.post('/signup',
                data=json.dumps({'username': 'testuser', 'password': 'testpass'}),
                content_type='application/json')
    
    # Tester la connexion
    response = client.post('/login',
                         data=json.dumps({'username': 'testuser', 'password': 'testpass'}),
                         content_type='application/json')
    
    assert response.status_code == 200
    assert 'access_token' in response.json

def test_login_wrong_password(client, cleanup_users):
    """Test: tentative de connexion avec un mot de passe incorrect."""
    # Créer un utilisateur
    client.post('/signup',
                data=json.dumps({'username': 'testuser', 'password': 'testpass'}),
                content_type='application/json')
    
    # Tester la connexion avec un mauvais mot de passe
    response = client.post('/login',
                         data=json.dumps({'username': 'testuser', 'password': 'wrongpass'}),
                         content_type='application/json')
    
    assert response.status_code == 401
    assert 'error' in response.json
    assert 'Nom d\'utilisateur ou mot de passe incorrect' in response.json['error']

def test_login_nonexistent_user(client, cleanup_users):
    """Test: tentative de connexion avec un utilisateur qui n'existe pas."""
    response = client.post('/login',
                         data=json.dumps({'username': 'nonexistent', 'password': 'testpass'}),
                         content_type='application/json')
    
    assert response.status_code == 401
    assert 'error' in response.json
    assert 'Nom d\'utilisateur ou mot de passe incorrect' in response.json['error']

def test_check_mongo_connection(client):
    """Test: vérification de la connexion MongoDB."""
    response = client.get('/check-mongo')
    
    assert response.status_code == 200
    assert 'message' in response.json
    assert 'Connexion à MongoDB réussie' in response.json['message']
