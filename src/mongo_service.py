import os
from pymongo import MongoClient

class MongoService:
    def __init__(self, app=None):
        """
        Initialise le service MongoDB à partir d'une application Flask ou des variables d'environnement.
        """
        if app:
            mongo_uri = app.config.get("MONGO_URI")
            mongo_user = app.config.get("MONGO_USER")
            mongo_password = app.config.get("MONGO_PASSWORD")
            mongo_db_name = app.config.get("MONGO_DB_NAME")
        else:
            mongo_host = os.getenv("MONGO_HOST", "localhost")
            mongo_port = int(os.getenv("MONGO_PORT", 27017))
            mongo_user = os.getenv("MONGO_USER", "admin")
            mongo_password = os.getenv("MONGO_PASSWORD", "password")
            mongo_db_name = os.getenv("MONGO_DB_NAME", "test")
            # Mise à jour de l'URI pour inclure la base de données dans l'URL et le mécanisme d'authentification
            mongo_uri = f"mongodb://{mongo_user}:{mongo_password}@{mongo_host}:{mongo_port}/{mongo_db_name}?authSource=admin"

        self.client = MongoClient(
            mongo_uri,
            username=mongo_user,
            password=mongo_password
        )
        self.db = self.client[mongo_db_name]
        if app:
            app.mongo_client = self.client
            app.db = self.db

    def get_or_create_collection(self, collection_name):
        """
        Vérifie si une collection existe dans la base MongoDB.
        La crée si elle n'existe pas et retourne l'objet collection.
        """
        try:
            if collection_name not in self.db.list_collection_names():
                print(f"Collection '{collection_name}' inexistante. Création en cours...")
                collection = self.db[collection_name]
                collection.insert_one({"_id": 0, "placeholder": True})
                collection.delete_one({"_id": 0})
                print(f"Collection '{collection_name}' créée avec succès.")
            else:
                print(f"Collection '{collection_name}' déjà existante.")
                collection = self.db[collection_name]
            return collection
        except Exception as e:
            print(f"Erreur lors de la gestion de la collection : {e}")
            return None
