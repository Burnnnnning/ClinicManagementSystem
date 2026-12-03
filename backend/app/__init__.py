import os

import click
from flask import Flask
from flask_cors import CORS
from .models import db
from .routes import patient_bp, doctor_bp, treatment_item_bp, patient_doctor_bp, patient_treatment_item_bp, \
    user_login_bp
from .routes.Charge import charge_bp
from .routes.Drug_Info import drug_info_bp
from .routes.Patient_Drug_Info import patient_drug_info_bp
from .services.User_Login import add_user_login
from .utils.my_custom_json_encoder import SQLAJSONProvider

def create_app():
    app = Flask(__name__)  # 创建 Flask 应用实例
    app.config.from_mapping(
        SECRET_KEY=os.environ.get('SECRET_KEY'),
        SQLALCHEMY_DATABASE_URI=os.environ.get('DATABASE_URL') or 'sqlite:///clinic.sqlite3',
        SQLALCHEMY_ENGINE_OPTIONS={'pool_pre_ping': True, 'hide_parameters': True},
    )

    db.init_app(app)  # 初始化数据库

    # 注册蓝图
    app.register_blueprint(patient_bp, url_prefix='/patient')
    app.register_blueprint(doctor_bp, url_prefix='/doctor')
    app.register_blueprint(treatment_item_bp, url_prefix='/treatment')
    app.register_blueprint(patient_doctor_bp, url_prefix='/patient_doctor')
    app.register_blueprint(patient_treatment_item_bp, url_prefix='/patient_treatment_item')
    app.register_blueprint(patient_drug_info_bp, url_prefix='/patient_drug_info')
    app.register_blueprint(user_login_bp, url_prefix='/user_login')
    app.register_blueprint(drug_info_bp, url_prefix='/drug')
    app.register_blueprint(charge_bp, url_prefix='/charge')

    CORS(app)  # 允许跨域请求

    app.json = SQLAJSONProvider(app)

    @app.cli.command('init-db')
    def init_db():
        """Create any missing clinic tables."""
        db.create_all()
        click.echo('数据库表已就绪。')

    @app.cli.command('create-user')
    @click.argument('username')
    @click.password_option()
    def create_user(username, password):
        """Create a local login account."""
        if not username.strip() or not password:
            raise click.ClickException('请输入用户名和非空密码。')
        if not add_user_login(username, password):
            raise click.ClickException('用户创建失败，请检查数据库或用户名是否已存在。')

    return app


