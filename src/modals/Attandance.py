from src.db import db


class Attendance(db.Model):
    _tablename_ = "attendances"

    id = db.Column(db.Integer, primary_key=True)
    student_id = db.Column(db.Integer, db.ForeignKey("students.id"), nullable=False)
    attendance_date = db.Column(db.Date, nullable=False)
    is_present = db.Column(db.Boolean, default=False, nullable=False)

    student = db.relationship("Student", backref='attendances', lazy=True)