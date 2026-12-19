from flask import Flask
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config["SECRET_KEY"] = "senha_super_secreta" 
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite///database.db"

db= SQLAlchemy(app)


if __name__ == "__main__":
    app.run(debug=True)


