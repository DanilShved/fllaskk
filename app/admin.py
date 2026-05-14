from flask_admin import Admin
from flask_admin.contrib.sqla import ModelView
from flask_login import current_user
from flask import redirect, url_for, flash, request
from app.extensions import db
from app.models import User, Post, Comment
from flask_bootstrap import Bootstrap

def setup_admin(app):
    Bootstrap(app)  # Добавляет Bootstrap 4
    admin = Admin(app, name='My Flask App Admin', url='/admin')

# Базовый класс с проверкой прав
class SecureModelView(ModelView):
    def is_accessible(self):
        return current_user.is_authenticated and current_user.username == 'admin'

    def inaccessible_callback(self, name, **kwargs):
        flash('Please login as admin to access this page.', 'danger')
        return redirect(url_for('auth.login', next=request.url))


# Настройка отображения пользователей
class UserAdmin(SecureModelView):
    column_list = ['id', 'username', 'email', 'registered_on']
    column_searchable_list = ['username', 'email']
    column_filters = ['username', 'email']
    form_columns = ['username', 'email']


# Настройка отображения постов
class PostAdmin(SecureModelView):
    column_list = ['id', 'title', 'created_at']
    column_searchable_list = ['title', 'body']
    column_filters = ['author.username']


# Настройка отображения комментариев
class CommentAdmin(SecureModelView):
    column_list = ['id', 'body', 'created_at']
    column_searchable_list = ['body']
    column_filters = ['user.username']


def setup_admin(app):
    # Убираем template_mode - он не поддерживается
    admin = Admin(app, name='Admin Panel')
    admin.add_view(UserAdmin(User, db.session, name='Users'))
    admin.add_view(PostAdmin(Post, db.session, name='Posts'))
    admin.add_view(CommentAdmin(Comment, db.session, name='Comments'))
    return admin