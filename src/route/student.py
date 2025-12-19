from flask import Blueprint,request,jsonify,session,render_template
student_blu = Blueprint("student",__name__)
from src.db import db
from src.modals.Student import Student
from flask_jwt_extended import jwt_required
@student_blu.route("/api/add-student",methods=["POST"])
@jwt_required()
def add_student():
    data = request.get_json()
    print(data)
   
    student = Student(
        name=data.get("name"),
        age=data.get("age"),
        father_name=data.get("father_name"),
        teacher_id=data.get("teacher_id"),
        email=data.get("email")

    )
   
    db.session.add(student)
    db.session.commit()
    return jsonify({"message":"student added successfully"
    })
@student_blu.route("/api/update-student/<int:id>",methods=["PUT"])
def update_student(id):
    data = request.get_json()
    student = Student.query.get(id)
    if not student:
        return jsonify({"message":"student not found"}),404
    student.name = data.get("name",student.name)
    student.age = data.get("age",student.age)
    student.email = data.get("email",student.email)
    student.father_name = data.get("father_name",student.father_name)
    student.teacher_id = data.get("teacher_id",student.teacher_id)
    db.session.commit()
    return jsonify({"message":"student updated successfully"})


@student_blu.route("/api/delete-student/<int:id>",methods=["DELETE"])
def delete_student(id):
    student = Student.query.get(id)
    if not student:
        return jsonify({"message":"student not found"}),404
    db.session.delete(student)
    db.session.commit()
    return jsonify({"message":"student deleted successfully"})



@student_blu.route("/api/get-student", methods=["GET"])
# @jwt_required()
def get_student():
    students = Student.query.all()
    student_list = []
    for student in students:
        student_info ={
            'id': student.id,
            'name': student.name,
            'age': student.age,
            'email': student.email,
            'father_name': student.father_name,
            'teacher_id': student.teacher_id
        }
        student_list.append(student_info)
    return jsonify({"students":student_list,"message":"student fetched successfully"})