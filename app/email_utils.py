from flask import render_template, current_app
from flask_mail import Message
from app import mail


def send_email(to, subject, template, **kwargs):
    """Отправка email"""
    msg = Message(subject, recipients=[to])
    msg.html = render_template(f'email/{template}.html', **kwargs)
    msg.body = render_template(f'email/{template}.txt', **kwargs)

    with current_app.app_context():
        mail.send(msg)

    return True


def send_welcome_email(user):
    """Отправка приветственного письма при регистрации"""
    return send_email(
        to=user.email,
        subject='Welcome to My Flask App!',
        template='welcome',
        username=user.username
    )


def send_password_reset_email(user, token):
    """Отправка письма для сброса пароля"""
    return send_email(
        to=user.email,
        subject='Password Reset Request',
        template='reset_password',
        username=user.username,
        token=token
    )