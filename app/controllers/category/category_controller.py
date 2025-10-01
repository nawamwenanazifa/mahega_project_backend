from flask import Blueprint, request, jsonify
from app.extensions import db
from app.models.category import Category
from app.status_codes import (
    HTTP_200_OK, HTTP_400_BAD_REQUEST,
    HTTP_404_NOT_FOUND, HTTP_409_CONFLICT, HTTP_500_INTERNAL_SERVER_ERROR,HTTP_403_FORBIDDEN

)
from flask_jwt_extended import jwt_required
from flask_jwt_extended import get_jwt_identity
from app.models.user import User


category = Blueprint('category', __name__, url_prefix='/api/categories')


# Create a new category
@category.route('/', methods=['POST'])
@jwt_required()
def create_category():
    try:
        identity = int(get_jwt_identity())
        current_user = User.query.get(identity)

        if current_user.user_type not in ['admin', 'super_admin']:
            return jsonify({'error': 'Only admins can create categories'}), HTTP_403_FORBIDDEN

        data = request.get_json()
        name = data.get('name')
        description = data.get('description')

        if not name:
            return jsonify({'message': 'Category name is required'}), HTTP_400_BAD_REQUEST

        if Category.query.filter_by(name=name).first():
            return jsonify({'message': 'Category with this name already exists'}), HTTP_409_CONFLICT

        new_category = Category(name=name, description=description)
        db.session.add(new_category)
        db.session.commit()

        return jsonify({
            'message': 'Category created successfully',
            'category': {
                'id': new_category.id,
                'name': new_category.name,
                'description': new_category.description
            }
        }), HTTP_200_OK

    except Exception as e:
        print(e)
        return jsonify({'message': 'Internal server error'}), HTTP_500_INTERNAL_SERVER_ERROR
    

# Get all categories
@category.route('/', methods=['GET'])
def get_categories():
    try:
        #Query parameters
        page = int(request.args.get('page', 1))
        per_page = int(request.args.get('per_page', 10))
        search = request.args.get('search', '')

        query = Category.query

        if search:
            query = query.filter(Category.name.ilike(f'%{search}%'))

        # Apply search filter if present
        if search:
            query = query.filter(Category.name.ilike(f'%{search}%'))
        
        # Apply pagination
        paginated_categories = query.paginate(page=page, per_page=per_page, error_out=False)


        result = [{
    'id': cat.category_id,
    'name': cat.name,
    'description': cat.description,
    'created_at': cat.created_at
} for cat in paginated_categories.items]


        return jsonify({''
             'message' : 'Categories retrieved successfully',
             'total': paginated_categories.total,
             'page': paginated_categories.page,
             'pages': paginated_categories.pages,
              'categories': result
              }), HTTP_200_OK
    

               
    except Exception as e:
      return jsonify({'message': 'Internal server error'}), HTTP_500_INTERNAL_SERVER_ERROR
    


    # Get a single category by ID
@category.route('/<int:category_id>', methods=['GET'])
def get_category(category_id):
    try:
        category = Category.query.get_or_404(category_id)

        # Include all products under this category

        product_data = [{
            'id': product_data.category_id,
            'name': product_data.name,
            'price': product_data.price,
            'description': product_data.description,
            'created_at': product_data.created_at
        } for product_data in category.products]

        return jsonify({
                'id': category.category_id,
                'name': category.name,
                'description': category.description,
                'created_at': category.created_at,
                'products': list(product_data)
        }), HTTP_200_OK
    
    except Exception as e:
        return jsonify({'message': 'Internal server error'}), HTTP_500_INTERNAL_SERVER_ERROR
    
# Update a category
@category.route('/<int:category_id>', methods=['PUT'])
@jwt_required()
def update_category(category_id):
    try:
    
        current_user = User.query.get(get_jwt_identity())

        if current_user.user_type not in ['admin', 'super_admin']:
            return jsonify({'error': 'Only admins can update categories'}), HTTP_403_FORBIDDEN

        category = Category.query.get_or_404(category_id)
        data = request.get_json()

        name = data.get('name')
        description = data.get('description')

    
        db.session.commit()

        return jsonify({
            'message': 'Category updated successfully',
            'category': {
                'id': category.category_id,
                'name': category.name,
                'description': category.description
            }
        }), HTTP_200_OK

    except Exception as e:
        return jsonify({'message': 'Internal server error'}), HTTP_500_INTERNAL_SERVER_ERROR


# Delete a category
@category.route('/<int:category_id>', methods=['DELETE'])
@jwt_required()
def delete_category(category_id):
    try:
        current_user = User.query.get(get_jwt_identity())

        if current_user.user_type not in ['admin', 'super_admin']:
            return jsonify({'error': 'Only admins can delete categories'}), HTTP_403_FORBIDDEN

        category = Category.query.get_or_404(category_id)

        db.session.delete(category)
        db.session.commit()

        return jsonify({'message': 'Category deleted successfully'}), HTTP_200_OK

    except Exception as e:
        return jsonify({'message': 'Internal server error'}), HTTP_500_INTERNAL_SERVER_ERROR
