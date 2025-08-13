import pytest
import os

@pytest.fixture(autouse=True)
def env_setup():
    """Configure les variables d'environnement pour les tests."""
    os.environ["SECRET_KEY"] = "my-secret"
    os.environ["JWT_SECRET_KEY"] = "my-jwt-secret"
    os.environ["MONGO_URI"] = "mongodb://localhost:27017/"
    os.environ["MONGO_USER"] = "admin"
    os.environ["MONGO_PASSWORD"] = "secretpassword"
    os.environ["MONGO_DB_NAME"] = "mongodb-instance"