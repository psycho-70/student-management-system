
from src.db import db
from src.modals.Attandance import Attendance
from src.route.student import Student
from flask_jwt_extended import jwt_required
from marshmallow import ValidationError
from src.schema.attandance import AttendanceCreateSchema
from flask import Blueprint, request, jsonify


attendance_bp = Blueprint("attendance", __name__)


@attendance_bp.route("/attendances", methods=["GET"])
@jwt_required()
def get_attendances():
    student_id = request.args.get("student_id", type=int)

    query = Attendance.query
    if student_id:
        query = query.filter_by(student_id=student_id)

    attendances = query.all()

    attendance_list = []

    for attendance in attendances:
        student = Student.query.get(attendance.student_id)
        attendance_data = {
            "id": attendance.id,
            "student_id": attendance.student_id,
            "student_name": student.name if student else None,
            "attendance_date": attendance.attendance_date.isoformat(),
            "is_present": attendance.is_present,
        }
        attendance_list.append(attendance_data)

    return jsonify({"data": attendance_list}), 200


@attendance_bp.route("/attendances", methods=["POST"])
@jwt_required()
def add_attendance():
    try:
        data = AttendanceCreateSchema().load(request.get_json() or request.form)
    except ValidationError as err:
        return jsonify(err.messages), 400

    attendance = Attendance(
        student_id=data["student_id"],
        attendance_date=data["attendance_date"],
        is_present=data["is_present"],
    )

    db.session.add(attendance)
    db.session.commit()

    return jsonify({"message": "Attendance marked successfully"}), 201