from flask import Flask
from config import DevelopmentConfig
from app.extensions import db, migrate, login, socketio, mail, cache


def create_app(config_class=DevelopmentConfig):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Инициализируем расширения с приложением
    db.init_app(app)
    migrate.init_app(app, db)
    login.init_app(app)
    socketio.init_app(app)
    mail.init_app(app)
    cache.init_app(app)

    # Импортируем модели ПОСЛЕ инициализации db
    from app import models

    # Импортируем blueprints
    from app.routes import main_bp
    from app.auth import auth_bp
    from app.api import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(api_bp, url_prefix='/api')

    # Импортируем socket события
    from app import socket_events

    # Настройка админ-панели
    from app.admin import setup_admin
    setup_admin(app)

    # Создаем таблицы и админа
    with app.app_context():
        db.create_all()

        # Создать admin пользователя если его нет
        from app.models import User
        admin_user = User.query.filter_by(username='admin').first()
        if not admin_user:
            admin = User(
                username='admin',
                email='admin@example.com'
            )
            admin.set_password('admin123')
            db.session.add(admin)
            db.session.commit()
            print("✅ Admin user created: admin / admin123")

    return app