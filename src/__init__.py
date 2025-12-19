from flask import Flask,jsonify
# from src.routes.home import home_bp
from src.route.student import student_blu
from src.route.teacher import teacher_blu
from src.modals.Student import Student
from src.modals.Teacher import Teacher
from src.db import db
from src.extension import bcrypt,jwt
from src.route.admin import admin_blu
from flask_cors import CORS
from datetime import timedelta
# from src..attandance import attendance_bp
from src.route.attandance import attendance_bp
# from src.routes.auth import auth_blu
def create_app():
    app = Flask(__name__)
    # app.register_blueprint(home_bp)
    app.register_blueprint(student_blu)
    app.register_blueprint(teacher_blu)
    app.register_blueprint(admin_blu)
    app.register_blueprint(attendance_bp)
    # app.register_blueprint(auth_blu)
    # app.register_blueprint(attandance_blu)
    # app.config['SECRET_KEY'] = 'your_secret_key'
    # Configure CORS
    CORS(app, resources={r"/*": {"origins": "*"}})  
    app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(days=2)
# # For production, specify your Next.js URL:
#     CORS(app, resources={r"/*": {"origins": "http://localhost:3000"}})  
    app.config['JWT_SECRET_KEY'] = 'my_jwt_secret_key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:@localhost/flask_admin'
    db.init_app(app)
    # db.init_app(app)
    bcrypt.init_app(app)
    jwt.init_app(app)
    with app.app_context():
        db.create_all()
    return app
