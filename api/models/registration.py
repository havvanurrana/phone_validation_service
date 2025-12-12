from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db=SQLAlchemy()
class Registration(db.Model):
    __tablename__='registrations'

    id= db.Column(db.Integer, primary_key=True, autoincrement=True)
    name=db.Column(db.String(100), nullable = False)
    email = db.Column(db.String(100), nullable =False)
    phone = db.Column(db.String(6), unique=True, nullable=False)
    created_at = db.Column(db.DateTime, default = datetime.utcnow)

    def to_dict(self):
        return {
            "id": self.id,
            "name":self.name,
            "email": self.email,
            "phone": self.phone,
            "created_at": self.created_at.isoformat(),
        }