from marshmallow import Schema, fields, validates, validate
from src.modals.Student import Student


class AttendanceCreateSchema(Schema):
    student_id = fields.Integer(required=True)
    attendance_date = fields.Date(required=True, format="%Y-%m-%d")
    is_present = fields.Boolean(required=True)

    @validates("student_id")
    def validate_student_id(self, value, **kwargs):
        student = Student.query.get(value)
        if not student:
            raise validate.ValidationError("Student with this id does not exist.")