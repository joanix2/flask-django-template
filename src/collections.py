# Connexion à la base MongoDB
from src.mongo_service import MongoService

# Initialisation du service MongoDB
mongo_service = MongoService()

# Users
USERS_COLLECTION_NAME = "users"
users_collection = mongo_service.get_or_create_collection(USERS_COLLECTION_NAME)

# Export the mongo service instance for use in other modules
mongo_client = mongo_service.client