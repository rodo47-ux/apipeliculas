from flask import Flask, request, jsonify
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# Crear base de datos
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///peliculas.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False

db = SQLAlchemy(app)

# Modelo
class Pelicula(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    titulo = db.Column(db.String(50), nullable=False)
    genero = db.Column(db.String(50), nullable=False)
    calificacion = db.Column(db.Float, nullable=False)

    def to_dict(self):
        return {
            "id": self.id,
            "titulo": self.titulo,
            "genero": self.genero,
            "calificacion": self.calificacion
        }

# Ruta principal
@app.route("/")
def home():
    return jsonify({"message": "Bienvenido al sistema de películas"})

# Listar todas las películas
@app.route("/peliculas", methods=["GET"])
def get_peliculas():
    peliculas = Pelicula.query.all()
    return jsonify([pelicula.to_dict() for pelicula in peliculas])

# Obtener una película por ID
@app.route("/peliculas/<int:id>", methods=["GET"])
def get_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if pelicula:
        return jsonify(pelicula.to_dict())

    return jsonify({"error": "No existe la película solicitada"}), 404

# Crear una película
@app.route("/peliculas", methods=["POST"])
def add_pelicula():
    data = request.get_json()

    nueva_pelicula = Pelicula(
        titulo=data["titulo"],
        genero=data["genero"],
        calificacion=data["calificacion"]
    )

    db.session.add(nueva_pelicula)
    db.session.commit()

    return jsonify(nueva_pelicula.to_dict()), 201

# Actualizar una película
@app.route("/peliculas/<int:id>", methods=["PUT"])
def update_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if not pelicula:
        return jsonify({"error": "No existe la película"}), 404

    data = request.get_json()

    pelicula.titulo = data.get("titulo", pelicula.titulo)
    pelicula.genero = data.get("genero", pelicula.genero)
    pelicula.calificacion = data.get("calificacion", pelicula.calificacion)

    db.session.commit()

    return jsonify(pelicula.to_dict())

# Eliminar una película
@app.route("/peliculas/<int:id>", methods=["DELETE"])
def delete_pelicula(id):
    pelicula = Pelicula.query.get(id)

    if not pelicula:
        return jsonify({"error": "No existe la película"}), 404

    db.session.delete(pelicula)
    db.session.commit()

    return jsonify({"message": "Película eliminada correctamente"})

# Iniciar aplicación
if __name__ == "__main__":
    with app.app_context():
        db.create_all()

    app.run(debug=True)