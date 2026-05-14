import pytest
from app import create_app, db
from app.models import User, Post

@pytest.fixture
def client():
    app = create_app('config.TestingConfig')
    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            yield client
            db.drop_all()

def test_home_page(client):
    resp = client.get('/')
    assert resp.status_code == 200
    assert b'Hello' in resp.data

def test_register_login(client):
    resp = client.post('/auth/register', data={
        'username': 'testuser',
        'email': 'test@example.com',
        'password': 'pass',
        'password2': 'pass'
    }, follow_redirects=True)
    assert b'Registration successful' in resp.data

    resp = client.post('/auth/login', data={
        'username': 'testuser',
        'password': 'pass'
    }, follow_redirects=True)
    assert b'testuser' in resp.data

def test_api_get_posts(client):
    resp = client.get('/api/posts')
    assert resp.status_code == 200