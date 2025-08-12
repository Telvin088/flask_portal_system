from flask_sqlalchemy import SQLAlchemy
from . import db
# db = SQLAlchemy()

class Student(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(150), unique=False, nullable=False)
    last_name = db.Column(db.String(150), unique=False, nullable=False)
    student_id = db.Column(db.Integer, nullable=False)
    course = db.Column(db.String(150), unique=False, nullable=False)
    branch = db.Column(db.String(50), unique=False, nullable=False)