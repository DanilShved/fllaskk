from flask import Blueprint, request, jsonify
from flask_restful import Api, Resource
from app.models import Post, User
from flask_login import login_required, current_user
from app.extensions import db  # вместо from app import db
api_bp = Blueprint('api', __name__)
api = Api(api_bp)

# Простой ресурс для постов
class PostListAPI(Resource):
    def get(self):
        posts = Post.query.all()
        return {'posts': [{'id': p.id, 'title': p.title, 'body': p.body, 'author': p.author.username} for p in posts]}

    @login_required
    def post(self):
        data = request.get_json()
        if not data or 'title' not in data or 'body' not in data:
            return {'error': 'Missing title or body'}, 400
        post = Post(title=data['title'], body=data['body'], author=current_user)
        db.session.add(post)
        db.session.commit()
        return {'message': 'Post created', 'id': post.id}, 201

class PostAPI(Resource):
    def get(self, post_id):
        post = Post.query.get(post_id)
        if not post:
            return {'error': 'Not found'}, 404
        return {'id': post.id, 'title': post.title, 'body': post.body}

    @login_required
    def put(self, post_id):
        post = Post.query.get(post_id)
        if not post:
            return {'error': 'Not found'}, 404
        if post.author != current_user:
            return {'error': 'Forbidden'}, 403
        data = request.get_json()
        if 'title' in data:
            post.title = data['title']
        if 'body' in data:
            post.body = data['body']
        db.session.commit()
        return {'message': 'Updated'}

    @login_required
    def delete(self, post_id):
        post = Post.query.get(post_id)
        if not post:
            return {'error': 'Not found'}, 404
        if post.author != current_user:
            return {'error': 'Forbidden'}, 403
        db.session.delete(post)
        db.session.commit()
        return {'message': 'Deleted'}

api.add_resource(PostListAPI, '/posts')
api.add_resource(PostAPI, '/posts/<int:post_id>')