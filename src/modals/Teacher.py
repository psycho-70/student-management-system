from src.db import db
# Make sure your Teacher model has the correct table definition
class Teacher(db.Model):
    __tablename__ = 'teachers'  # Make sure it's lowercase 'tablename'
    
    id = db.Column(db.Integer, primary_key=True)  # This should create PRIMARY KEY
    name = db.Column(db.String(100), nullable=False)
    subject = db.Column(db.String(100), nullable=False)
    
    # Add relationship
    students = db.relationship('Student', backref='teacher', lazy=True)
    
    