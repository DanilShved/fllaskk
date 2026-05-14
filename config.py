import os
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'dev-key'
    SQLALCHEMY_DATABASE_URI = os.environ.get('DATABASE_URL') or 'sqlite:///app.db'
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    DEBUG = False
    TESTING = False

    # Настройки кэширования
    CACHE_TYPE = 'SimpleCache'  # Для разработки
    CACHE_DEFAULT_TIMEOUT = 300  # 5 минут
    CACHE_THRESHOLD = 1000  # Максимум элементов в кэше


class DevelopmentConfig(Config):
    DEBUG = True
    CACHE_TYPE = 'SimpleCache'
    CACHE_DEFAULT_TIMEOUT = 60  # 1 минута для разработки


class ProductionConfig(Config):
    DEBUG = False
    CACHE_TYPE = 'RedisCache'  # Для продакшена лучше использовать Redis
    CACHE_REDIS_URL = os.environ.get('REDIS_URL', 'redis://localhost:6379/0')

    # Настройки для email (для тестирования используем консольный вывод)
    MAIL_SERVER = os.environ.get('MAIL_SERVER') or 'smtp.gmail.com'
    MAIL_PORT = int(os.environ.get('MAIL_PORT') or 587)
    MAIL_USE_TLS = os.environ.get('MAIL_USE_TLS', 'True') == 'True'
    MAIL_USERNAME = os.environ.get('MAIL_USERNAME')
    MAIL_PASSWORD = os.environ.get('MAIL_PASSWORD')
    MAIL_DEFAULT_SENDER = os.environ.get('MAIL_DEFAULT_SENDER')


class DevelopmentConfig(Config):
    DEBUG = True
    # В режиме разработки используем консольный вывод
    MAIL_SUPPRESS_SEND = True  # Не отправляет реальные письма


class TestingConfig(Config):
    TESTING = True
    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    MAIL_SUPPRESS_SEND = True


class ProductionConfig(Config):
    DEBUG = False
    MAIL_SUPPRESS_SEND = False