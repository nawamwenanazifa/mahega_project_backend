from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.contact_message import ContactMessage
from datetime import datetime


#create blueprint
contact_message = Blueprint('contact_message', __name__, url_prefix='/api/contact-messages')

@contact_message.route('/', methods=['POST'])
def create_contact_message():
    data = request.get_json()

    if not data or not all(key in data for key in ('name', 'email', 'message')):
        return jsonify({'message': 'Name, email, and message are required'}), 400
    

    try:
        new_message = ContactMessage(
            name=data['name'],
            email=data['email'],
            message=data['message'],
            created_at=datetime.utcnow()
        )
        db.session.add(new_message)
        db.session.commit()

        return jsonify({
            'message': 'Contact message created successfully',
            'contact_message': {
                'id': new_message.id,
                'name': new_message.name,
                'email': new_message.email,
                'message': new_message.message,
                'created_at': new_message.created_at
            }
        }), 201
    
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'An error occurred while creating the contact message', 'error': str(e)}), 500
    

    #GET ALL
@contact_message.route('/', methods=['GET'])
def get_all_contact_messages():
    try:
        messages = ContactMessage.query.order_by(contact_message.desc()).all()
        messages_list = [{
            'id': msg.id,
            'name': msg.name,
            'email': msg.email,
            'message': msg.message,
            'created_at': msg.created_at
        } for msg in messages]

        return jsonify({'contact_messages': messages_list}), 200
    
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'An error occurred while fetching contact messages', 'error': str(e)}), 500
   


    #GET BY ID
@contact_message.route('/<int:message_id>', methods=['GET'])
def get_contact_message_by_id(message_id):
    try:
        msg = ContactMessage.query.get(message_id)
        if not msg:
            return jsonify({'message': 'Contact message not found'}), 404

        message_data = {
            'id': msg.id,
            'name': msg.name,
            'email': msg.email,
            'message': msg.message,
            'created_at': msg.created_at
        }

        return jsonify({'contact_message': message_data}), 200
    
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'An error occurred while fetching the contact message', 'error': str(e)}), 500
    

    #UPDATE BY ID
@contact_message.route('/<int:message_id>', methods=['PUT'])
def update_contact_message(message_id):
    data = request.get_json()
    try:
        msg = ContactMessage.query.get(message_id)
        if not msg:
            return jsonify({'message': 'Contact message not found'}), 404

        if 'name' in data:
            msg.name = data['name']
        if 'email' in data:
            msg.email = data['email']
        if 'message' in data:
            msg.message = data['message']

        db.session.commit()

        return jsonify({
            'message': 'Contact message updated successfully',
            'contact_message': {
                'id': msg.id,
                'name': msg.name,
                'email': msg.email,
                'message': msg.message,
                'created_at': msg.created_at
            }
        }), 200
    
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'An error occurred while updating the contact message', 'error': str(e)}), 500
    

    #DELETE BY ID
@contact_message.route('/<int:message_id>', methods=['DELETE'])
def delete_contact_message(message_id):
    try:
        msg = ContactMessage.query.get(message_id)
        if not msg:
            return jsonify({'message': 'Contact message not found'}), 404

        db.session.delete(msg)
        db.session.commit()

        return jsonify({'message': 'Contact message deleted successfully'}), 200
    
    except Exception as e:
        print("Error:", e)
        return jsonify({'message': 'An error occurred while deleting the contact message', 'error': str(e)}), 500