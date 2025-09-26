from flask import Blueprint, request, jsonify
from models import db, User, Apartment
from datetime import datetime
from sqlalchemy.orm import joinedload

# Création du blueprint
apartments_bp = Blueprint('apartments', __name__)

# 🔹 Récupérer tous les appartements
@apartments_bp.route('/apartments', methods=['GET'])
def get_apartments():
    apartments = Apartment.query.options(joinedload(Apartment.owner)).all()
    result = []
    for a in apartments:
        result.append({
            "id": a.id,
            "title": a.title,
            "description": a.description,
            "price": a.price,
            "created_at": a.created_at.isoformat(),
            "owner": {"id": a.owner.id, "username": a.owner.username} if a.owner else None
        })
    return jsonify(result)

# 🔹 Récupérer un appartement par ID
@apartments_bp.route('/apartments/<int:id>', methods=['GET'])
def get_apartment(id):
    a = Apartment.query.get_or_404(id, description="Apartment not found")
    return jsonify({
        "id": a.id,
        "title": a.title,
        "description": a.description,
        "price": a.price,
        "created_at": a.created_at.isoformat(),
        "owner": {"id": a.owner.id, "username": a.owner.username} if a.owner else None
    })

# 🔹 Ajouter un appartement
@apartments_bp.route('/apartments', methods=['POST'])
def add_apartment():
    data = request.get_json()
    if not data or 'title' not in data or 'price' not in data or 'user_id' not in data:
        return jsonify({'error': 'title, price, and user_id are required'}), 400

    user = User.query.get(data['user_id'])
    if not user:
        return jsonify({'error': 'Owner user not found'}), 404

    new_apartment = Apartment(
        title=data['title'],
        description=data.get('description'),
        price=data['price'],
        owner=user
    )
    db.session.add(new_apartment)
    db.session.commit()
    return jsonify({'message': 'Apartment created successfully', 'apartment_id': new_apartment.id}), 201

# 🔹 Mettre à jour un appartement
@apartments_bp.route('/apartments/<int:id>', methods=['PUT'])
def update_apartment(id):
    a = Apartment.query.get_or_404(id, description="Apartment not found")
    data = request.get_json()
    if not data:
        return jsonify({'error': 'No data provided'}), 400

    if 'title' in data:
        a.title = data['title']
    if 'description' in data:
        a.description = data['description']
    if 'price' in data:
        a.price = data['price']
    if 'user_id' in data:
        user = User.query.get(data['user_id'])
        if not user:
            return jsonify({'error': 'Owner user not found'}), 404
        a.owner = user

    db.session.commit()
    return jsonify({'message': 'Apartment updated successfully'})

# 🔹 Supprimer un appartement
@apartments_bp.route('/apartments/<int:id>', methods=['DELETE'])
def delete_apartment(id):
    a = Apartment.query.get_or_404(id, description="Apartment not found")
    db.session.delete(a)
    db.session.commit()
    return jsonify({'message': 'Apartment deleted successfully'})
