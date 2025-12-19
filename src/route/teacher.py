from flask import Blueprint,request,jsonify,session,render_template
from src.modals.Teacher import Teacher
from src.db import db
from flask_jwt_extended import jwt_required
teacher_blu = Blueprint("teacher",__name__)

@teacher_blu.route("/api/add-teacher",methods=["POST"])
@jwt_required()
def add_teacher():
    data = request.get_json()
    print(data)
    teachers = Teacher(
        name=data.get("name"),
        subject=data.get("subject")
    )
    db.session.add(teachers)
    db.session.commit()
    return jsonify({"message":"teacher added successfully"
    })
@teacher_blu.route("/api/get-teachers", methods=["GET"])
# @jwt_required()
def get_teachers():
    teachers = Teacher.query.all()
    teacher_list = []
    for teacher in teachers:
        teacher_info ={
            'id': teacher.id,
            'name': teacher.name,
            'subject': teacher.subject
        }
        teacher_list.append(teacher_info)
    return jsonify(teacher_list)

@teacher_blu.route("/api/update-teacher/<int:id>",methods=["PUT"])
def update_teacher(id):
    data = request.get_json()
    teacher = Teacher.query.get(id)
    if not teacher:
        return jsonify({"message":"teacher not found"}),404
    teacher.name = data.get("name",teacher.name)
    teacher.subject = data.get("subject",teacher.subject)
    db.session.commit()
    return jsonify({"message":"teacher updated successfully"})

@teacher_blu.route("/api/delete-teacher/<int:id>",methods=["DELETE"])
def delete_teacher(id):
    teacher = Teacher.query.get(id)
    if not teacher:
        return jsonify({"message":"teacher not found"}),404
    db.session.delete(teacher)
    db.session.commit()
    return jsonify({"message":"teacher deleted successfully"})