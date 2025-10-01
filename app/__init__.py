from flask import Flask
from flask_cors import CORS
from app.extensions import db, migrate, jwt, bcrypt



# from config import Config   # import Config class


def create_app():
    app = Flask(__name__)
    CORS(app)  # Enable CORS
    app.config.from_object('config.Config')  #  Correct way

    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    

    # Import models for migration
    from app.models.user import User
    from app.models.category import Category
    from app.models.product import Product
    from app.models.order_item import OrderItem
    from app.models.order import Order
    from app.models.contact_message import ContactMessage

    # Register blueprints
    # Blueprints
    from app.controllers.auth.auth_controller import auth
    from app.controllers.user.user_controller import user
    from app.controllers.category.category_controller import category
    from app.controllers.product.product_controller import product_bp
    from app.controllers.contact_message.contact_message_controller import contact_message
    from app.controllers.order_item.order_item_controller import order_item
    from app.controllers.order.order_controller import order
    app.register_blueprint(auth)
    app.register_blueprint(user)
    app.register_blueprint(category)
    app.register_blueprint(product_bp)   #
    app.register_blueprint(contact_message)
    app.register_blueprint(order)
    app.register_blueprint(order_item)

    @app.route('/')
    def home():
        return "Welcome to the E-commerce API"

    return app
