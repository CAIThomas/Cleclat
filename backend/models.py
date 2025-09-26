from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
from werkzeug.security import generate_password_hash, check_password_hash

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'user'
    
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(128), unique=True, nullable=False)
    email = db.Column(db.String(128), unique=True, nullable=False)
    password_hash = db.Column(db.String(256), nullable=False)  # <-- augmenter à 256
    created_at = db.Column(db.DateTime, default=datetime.utcnow)


    # Relation avec les appartements
    apartments = db.relationship('Apartment', backref='owner', lazy=True)

    # Méthode pour définir le mot de passe
    def set_password(self, password):
        self.password_hash = generate_password_hash(password)
    
    # Méthode pour vérifier le mot de passe
    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Apartment(db.Model):
    __tablename__ = 'apartment'
    
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True)
    price = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Clé étrangère vers User
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'), nullable=False)
