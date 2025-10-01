# from app.extensions import db
# from datetime import datetime


# class ContactMessage(db.Model):
#     contact_id = db.Column(db.Integer, primary_key=True)
#     name = db.Column(db.String(100), nullable=False)
#     email = db.Column(db.String(120), nullable=False)
#     subject = db.Column(db.String(150), nullable=False)
#     message = db.Column(db.Text(), nullable=False)
#     created_at = db.Column(db.DateTime, default=datetime.utcnow)

#     def __repr__(self):
#         return f"<ContactMessage from {self.name} - {self.subject}>"

from app.extensions import db
from datetime import datetime


class ContactMessage(db.Model):
    __tablename__ = 'contact_messages'

    contact_id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), nullable=False)
    subject = db.Column(db.String(150), nullable=False)
    message = db.Column(db.Text(), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def __repr__(self):
        return f"<ContactMessage from {self.name} - {self.subject}>"
