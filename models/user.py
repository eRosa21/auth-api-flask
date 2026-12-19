from app import db

class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usarname = db.Column(db.String(80), nullable = False, unique = False)
    email = db.Column(db.String(80), nullable = False, unique = True)
    password = db.password(db.String(80), nullable = False)