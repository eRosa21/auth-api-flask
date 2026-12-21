from flask import Flask,request, jsonify
from models.user import User
from database import db
from flask_login import LoginManager


app = Flask(__name__)
app.config["SECRET_KEY"] = "senha_super_secreta" 
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///database.db"

login_manager = LoginManager()
db.init_app(app)
login_manager.init_app(app)


@app.route("/login", methods = ["POST"])
def login():
    data = request.json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not password or not (username or email):
        return jsonify({"message": "Informe username ou email, e a senha"}), 400

    if username:
        user = User.query.filter_by(username=username).first()
    else:
        user = User.query.filter_by(email=email).first()

    if user and user.password == password:
        return jsonify({"message": "Login bem-sucedido"}), 200

    return jsonify({"message": "Credenciais inválidas"}), 401

if __name__ == "__main__":
    app.run(debug=True)


