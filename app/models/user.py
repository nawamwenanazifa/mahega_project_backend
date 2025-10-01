# from app import db
# from datetime import datetime

# class User(db.Model):
#    user_id = db.Column(db.Integer, primary_key=True)
#    name = db.Column(db.String(100), nullable=False)   

#    email = db.Column(db.String(120), unique=True, nullable=False)
#    contact = db.Column(db.String(50), nullable=False)
#    password = db.Column(db.Text(), nullable=False)
#    created_at = db.Column(db.DateTime, default=datetime.utcnow)


#    def __repr__(self):
#        return f"<User {self.email}({self.user_type})>"
   
#    def get_name(self):
#        return self.name
   

from app.extensions import db
from datetime import datetime


class User(db.Model):
    __tablename__ = 'users'

    user_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(255), nullable=False)
    email = db.Column(db.String(255), unique=True, nullable=False)
    contact = db.Column(db.String(50), nullable=False)
    password = db.Column(db.Text, nullable=False)
    user_type = db.Column(db.String(50), default='customer')  # e.g., admin, customer
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    # orders = db.relationship('Order', back_populates='user')
    # chats = db.relationship('Chat', back_populates='user')

    def __init__(self, name, email, contact, password):
        super(User, self).__init__()
        self.name = name
        self.email = email
        self.contact = contact
        self.password = password

    # def __repr__(self) -> str:
    #     return f"<User {self.email}>"
