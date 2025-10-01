# from app.extensions import db
# from datetime import datetime

# class Product(db.Model):
#     __tablename__ = 'products'
#     product_id = db.Column(db.Integer, primary_key=True)
#     image_url = db.Column(db.String(255), nullable=True)
#     name = db.Column(db.String(150), nullable=False, unique=True)
#     brand = db.Column(db.String(100), nullable=False)
#     description = db.Column(db.Text(), nullable=True)
#     price = db.Column(db.Float, nullable=False)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)


#     # Foreign Key to Category
#     category_id = db.Column(db.Integer, db.ForeignKey('category.category_id'), nullable=False)


#     def __repr__(self):
#         return f"<Product {self.name} - ${self.price}>"

from app.extensions import db
from datetime import datetime


class Product(db.Model):
    __tablename__ = 'products'

    product_id = db.Column(db.Integer, primary_key=True)
    image_url = db.Column(db.String(255), nullable=True)
    name = db.Column(db.String(150), nullable=False, unique=True)
    brand = db.Column(db.String(100), nullable=False)
    description = db.Column(db.Text(), nullable=True)
    price = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    category_id = db.Column(db.Integer, db.ForeignKey('categories.category_id'), nullable=False)

    category = db.relationship('Category', back_populates='products')
    order_items = db.relationship('OrderItem', back_populates='product')

    def __repr__(self):
        return f"<Product {self.name} - ${self.price}>"
