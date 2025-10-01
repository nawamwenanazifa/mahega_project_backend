from flask import Blueprint, request, jsonify
from app.status_codes import (
    HTTP_400_BAD_REQUEST,
    HTTP_409_CONFLICT,
    HTTP_500_INTERNAL_SERVER_ERROR,
    HTTP_401_UNAUTHORIZED,
    HTTP_201_CREATED,
    HTTP_403_FORBIDDEN
)
import validators
from app.models.user import User
from app.extensions import db, bcrypt
from flask_jwt_extended import jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash

# users blueprint
user = Blueprint('user', __name__, url_prefix='/api/users')


# Users Admin endpoint
@user.route('/create-admin', methods=['POST'])
@jwt_required()
def create_admin():
    try:
        identity = int(get_jwt_identity())
        print("JWT identity:", identity)

        current_user = User.query.get(identity)
        print("Current user:", current_user)

        if current_user.user_type != 'super_admin':
            return jsonify({'error': 'Only super admins can create admin users'}), HTTP_403_FORBIDDEN
        
        data = request.get_json()
        print("Received:", data)

        name = data.get('name')
        email = data.get('email')
        contact = data.get('contact')
        password = data.get('password')

        # Validation
        if not name or not email or not contact or not password:
            return jsonify({'message': 'All fields are required'}), HTTP_400_BAD_REQUEST

        if not validators.email(email):
            return jsonify({'message': 'Invalid email format'}), HTTP_400_BAD_REQUEST

        if User.query.filter_by(email=email).first():
            return jsonify({'message': 'Email already registered'}), HTTP_409_CONFLICT

        hashed_password = bcrypt.generate_password_hash(password).decode('utf-8')

        new_admin = User(
            name=name,
            email=email,
            contact=contact,
            password=hashed_password,
            user_type='admin'
        )

        db.session.add(new_admin)
        db.session.commit()

        return jsonify({
            "message": f"{new_admin.get_name()} registered successfully as {new_admin.user_type}.",
            "user": {
                "user_id": new_admin.user_id,
                "name": new_admin.name,
                "email": new_admin.email,
                "contact": new_admin.contact,
                "user_type": new_admin.user_type
            }
        }), HTTP_201_CREATED

    except Exception as e:
        db.session.rollback()
        return jsonify({
            'error': 'An error occurred while creating the admin user',
            'details': str(e)
        }), HTTP_500_INTERNAL_SERVER_ERROR


# ✅ Guest user endpoint (moved out of create_admin)
@user.route('/create-guest', methods=['POST'])
def create_guest_user():
    data = request.get_json()

    name = data.get('name', 'Guest User')
    email = data.get('email', 'guest@example.com')
    contact = data.get('contact', '000-000-0000')
    password = data.get('password', 'guestpassword')

    hashed_password = generate_password_hash(password)
    guest_id = 7777

    existing_guest = User.query.filter_by(user_id=guest_id).first()
    if existing_guest:
        return jsonify({"message": "Guest user already exists."}), 400

    guest_user = User(
        user_id=guest_id,
        name=name,
        email=email,
        contact=contact,
        password=hashed_password,
        user_type='guest'
    )

    try:
        db.session.add(guest_user)
        db.session.commit()

        return jsonify({
            "message": "Guest user created successfully.",
            "user": {
                "user_id": guest_user.user_id,
                "name": guest_user.name,
                "email": guest_user.email,
                "contact": guest_user.contact,
                "user_type": guest_user.user_type
            }
        }), HTTP_201_CREATED
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": "Failed to create guest user", "details": str(e)}), HTTP_500_INTERNAL_SERVER_ERROR
