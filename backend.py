import os
from flask import Flask, jsonify
from flask_cors import CORS
from pymongo import MongoClient
from frontend import Frontend

class Backend:
    def __init__(self, mongo_uri: str, db_name: str, collection_name: str):
        self.client = MongoClient(mongo_uri)
        self.collection = self.client[db_name][collection_name]

    def get_items(self) -> list[dict]:
        projection = {
            "_id": 0,
            "id": 1,
            "nombre": 1,
            "precio": 1,
            "categoria": 1,
            "stock": 1,
            "imagen": 1,
            "descripcion": 1,
            "fechaCreacion": 1,
            "__v": 1,
            "descuento": 1,
            "fechamodificacion": 1
        }
        docs = list(self.collection.find({}, projection).sort("nombre", 1))
        return docs

def create_app() -> Flask:
    mongo_uri = os.getenv(
        "MONGO_URI",
        "mongodb+srv://juhuh3001_db_user:Espe123@cluster0.olchaay.mongodb.net/?retryWrites=true&w=majority&appName=Cluster0",
    )
    db_name = os.getenv("MONGO_DB", "test")
    collection_name = os.getenv("MONGO_COLLECTION", "products")

    backend = Backend(mongo_uri, db_name, collection_name)
    frontend = Frontend()
    app = Flask(__name__)
    CORS(app)

    @app.route("/")
    def index():
        items = backend.get_items()
        return frontend.render(items)

    @app.route("/api/items")
    def api_items():
        return jsonify(backend.get_items())

    return app

# Para producción (Gunicorn en Render)
app = create_app()

if __name__ == "__main__":
    app.run(debug=True, host="0.0.0.0", port=int(os.getenv("PORT", "4010")))
