import bcrypt
from src.db import db
from flask import Blueprint, request, jsonify
from src.extension import jwt
from src.modals.Admin import Admin
from src.schema.admin import AdminSchema
from marshmallow import ValidationError
from flask_jwt_extended import create_access_token
import os
from werkzeug.utils import secure_filename
admin_blu = Blueprint("admin", __name__)

# Create schema instances
admin_schema = AdminSchema()
admin_login_schema = AdminSchema(only=("email", "password"))

@admin_blu.route("/api/signup", methods=["POST"])
def add_admin():
    try:
        data = request.form
        username = data.get("username")
        email = data.get("email")
        is_super_admin = True if data.get("is_super_admin") == 'true' else False
        file =request.files.get("file")
        filename =secure_filename(file.filename)
       
       
        # existing_admin = Admin.query.filter((Admin.username == username) | (Admin.email == email)).first()
        # return existing_admin, 405
        # if existing_admin:
        #     return jsonify({"message": "Username or email already exists"}), 400
        
        # adminschema = admin_schema.load(data)
      
        if not os.path.exists('src/static/images'):
            os.makedirs('src/static/images')
        file_path = f'src/static/images/{filename}'
        file.save(file_path)

        

          
        admin = Admin(
            username= username,
            email=email,
            is_super_admin=is_super_admin,
            file=filename

        )
        admin.set_password(data["password"])
        db.session.add(admin)
        db.session.commit()
        
    
        
        # Serialize the response (excluding password)
        admin_data = admin_schema.dump(admin)
        
        return jsonify({
            "message": "Admin added successfully",
            "admin": admin_data,
        }), 201
        
    except ValidationError as err:
        return jsonify({"message": "Validation failed", "errors": err.messages}), 400
    except Exception as e:
        db.session.rollback()
        return jsonify({"message": str(e)}), 500

@admin_blu.route("/api/login", methods=["POST"])  # Changed from GET to POST
def admin_login():
    try:
        # Validate login data
        data = request.get_json()
        try:
            admin_login_schema.load(data)
        except ValidationError as err:
            return jsonify({"message": "Validation failed", "errors": err.messages}), 400
        
        email = data["email"]
        password = data["password"]

        admin = Admin.query.filter_by(email=email).first()
        
        if admin and admin.check_password(password):
            token = create_access_token(identity=str(admin.id))
            return jsonify({
                "message": "Login successful", 
                "token": token,
                "admin": admin_schema.dump(admin)
               
            })
        else:
            return jsonify({"message": "Invalid email or password"}), 401
            
    except ValidationError as err:
        return jsonify({"message": "Validation failed", "errors": err.messages}), 400