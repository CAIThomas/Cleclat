from flask import Blueprint, request, jsonify
from models import db, User, Apartment
from datetime import datetime
from sqlalchemy.orm import joinedload

users_bp = Blueprint('users', __name__)
apartments_bp = Blueprint('apartments', __name__)

# -------------------- USERS --------------------

# 🔹 Récupérer tous les utilisateurs (avec pagination)
@users_bp.route('/users', methods=['GET'])
def get_users():
    users = User.query.options(joinedload(User.apartments)).all()
    result = []
    for user in users:
        result.append({
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "created_at": user.created_at.isoformat(),
            "apartments": [{"id": a.id, "title": a.title} for a in user.apartments]
        })
    return jsonify({
        "page": 1,
        "per_page": 10,
        "total": len(result),
        "users": result
    })

# 🔹 Récupérer un utilisateur par ID
@users_bp.route('/users/<int:id>', methods=['GET'])
def get_user(id):
    user = User.query.get_or_404(id, description="User not found")
    return jsonify({
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at.isoformat(),
        "apartments": [{"id": a.id, "title": a.title} for a in user.apartments]
    })

# 🔹 Ajouter un utilisateur
@users_bp.route('/users', methods=['POST'])
def add_user():
    data = request.get_json()
    if not data or 'username' not in data or 'email' not in data or 'password' not in data:
        return jsonify({'error': 'username, email, and password are required'}), 400

    if User.query.filter_by(username=data['username']).first():
        return jsonify({'error': 'Username already exists'}), 400
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email already exists'}), 400

    new_user = User(
        username=data['username'],
        email=data['email']
    )
    new_user.set_password(data['password'])

    db.session.add(new_user)
    db.session.commit()
    return jsonify({'message': 'User created successfully', 'user_id': new_user.id}), 201

# 🔹 Mettre à jour un utilisateur
@users_bp.route('/users/<int:id>', methods=['PUT'])
def update_user(id):
    user = User.query.get_or_404(id, description="User not found")
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    if 'username' in data:
        user.username = data['username']
    if 'email' in data:
        user.email = data['email']
    if 'password' in data:
        user.set_password(data['password'])

    db.session.commit()
    return jsonify({'message': 'User updated successfully'})

# 🔹 Supprimer un utilisateur
@users_bp.route('/users/<int:id>', methods=['DELETE'])
def delete_user(id):
    user = User.query.get_or_404(id, description="User not found")
    db.session.delete(user)
    db.session.commit()
    return jsonify({'message': 'User deleted successfully'})

from flask import request, jsonify
from models import db, User

@users_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    if not data or not data.get("email") or not data.get("password"):
        return jsonify({"error": "Email and password are required"}), 400

    user = User.query.filter_by(email=data["email"]).first()
    if user and user.check_password(data["password"]):
        return jsonify({
            "message": "Login successful",
            "user": {"id": user.id, "username": user.username, "email": user.email}
        }), 200

    return jsonify({"error": "Invalid credentials"}), 401
