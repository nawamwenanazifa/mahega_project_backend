# from app.extensions import db
# from datetime import datetime


# class OrderItem(db.Model):
#     order_item_id = db.Column(db.Integer, primary_key=True)
#     quantity = db.Column(db.Integer, nullable=False)
#     price = db.Column(db.Float, nullable=False)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)

#     # Foreign Keys
#     order_id = db.Column(db.Integer, db.ForeignKey('order.order_id'), nullable=False)
#     product_id = db.Column(db.Integer, db.ForeignKey('product.product_id'), nullable=False)

#     def __repr__(self):
#         return f"<OrderItem {self.order_item_id} - Order {self.order_id} - Product {self.product_id}>"

from app.extensions import db
from datetime import datetime


class OrderItem(db.Model):
    __tablename__ = 'order_items'

    order_item_id = db.Column(db.Integer, primary_key=True)
    quantity = db.Column(db.Integer, nullable=False)
    price = db.Column(db.Float, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    order_id = db.Column(db.Integer, db.ForeignKey('orders.order_id'), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey('products.product_id'), nullable=False)

    order = db.relationship('Order', back_populates='order_items')
    product = db.relationship('Product', back_populates='order_items')

    def __repr__(self):
        return f"<OrderItem {self.order_item_id} - Order {self.order_id} - Product {self.product_id}>"
