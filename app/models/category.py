# from app.extensions import db
# from datetime import datetime


# class Category(db.Model):
#     category_id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False, unique=True)
#     description = db.Column(db.Text(), nullable=True)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)

    
#      #Relationship: A category can have many products
#     products = db.relationship('Product', backref='category', lazy=True)
#     def __repr__(self):
#         return f"<Category {self.name}>"

from app.extensions import db
from datetime import datetime


class Category(db.Model):
    __tablename__ = 'categories'

    category_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False, unique=True)
    description = db.Column(db.Text(), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    products = db.relationship('Product', back_populates='category')

    def __repr__(self):
        return f"<Category {self.name}>"














