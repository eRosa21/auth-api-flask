from flask import Flask,request, jsonify
from models.user import User
from database import db
from flask_login import LoginManager, login_user, current_user, logout_user, login_required
import bcrypt


app = Flask(__name__)
app.config["SECRET_KEY"] = "senha_super_secreta" 
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+pymysql://admin:admin@127.0.0.1:3307/flask-crud"

login_manager = LoginManager()
db.init_app(app)
login_manager.init_app(app)

login_manager.login_view = "login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

@app.route("/login", methods = ["POST"])
def login():
    data = request.json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    
    if username and password:
        user = User.query.filter_by(username=username).first()
        
        if user and bcrypt.checkpw(str.encode(password),str.encode(user.password)):
           login_user(user)
           return jsonify({"message": "Login bem-sucedido"}), 200

    return jsonify({"message": "Credenciais inválidas"}), 401

@app.route("/logout", methods=["GET"])
@login_required
def logout():
    logout_user()
    return jsonify({"message": "Logout bem-sucedido"})

@app.route("/register", methods=["POST"])
def register():
    data = request.json()
    username = data.get("username")
    email = data.get("email")
    password = data.get("password")
    
    if username and email and password:
        hashed_password = bcrypt.hashpw(str.encode(password), bcrypt.gensalt())
        user = User(username=username, email=email, password= hashed_password, role="user")
        db.session.add(user)
        db.session.commit()
        return jsonify({"message": "Usuario cadastrados com sucesso"})
        
    return jsonify({"message": "Dados inválidos"}), 400


@app.route("/user/<int:user_id>", methods= ["GET"])
@login_required
def ler_user(user_id):
    user = User.query.get(user_id)
    
    if user:
        return jsonify({"username":user.username})
    
    return jsonify({"message": "Usuario não encontrado"}),404
 
@app.route("/user/<int:user_id>", methods= ["GET"])
@login_required
def atualizar_user(user_id):
    data = request.json()
    user = User.query.get(user_id)
    
    if user_id != current_user.id and current_user.role == "user":
        return jsonify({"message": "Não é possível atualizar outro usuário quando não for admin"}), 403
    
    if user and data.get("password"):
        user.password = data.get("password", user.password)
        user.email = data.get("email", user.email)
        db.session.commit()
        
        return jsonify({"message": "Informações do usuário atualizado com sucesso"})
    
    return jsonify({"message": "Usuario não encontrado"}),404           

@app.route("/user/<int:user_id>", methods= ["DELETE"])
@login_required
def deletar_user(user_id):
    user = User.query.get(user_id)
    
    if current_user.role != "admin":
        return jsonify({"message": "Não é possível deletar outro usuário quando não for admin"}), 403
    
    if user_id == current_user.id:
        return jsonify ({"message": "Não é possível deletar o seu usuário quando estiver logado"}), 403

    if user and user_id != current_user.id:
        db.session.delete(user)
        db.session.commit()
        return jsonify({"message": f"Usuario {user.id} deletado com sucesso"})
    
    return jsonify({"message": "Usuario não encontrado"}),404           

    
    
if __name__ == "__main__":
    app.run(debug=True)


