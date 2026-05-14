from flask import render_template, flash, redirect, url_for, request, Blueprint
from flask_login import login_required, current_user
from app.models import User, Post, Comment
from app.forms import CommentForm, PostForm
from app.extensions import db, cache  # вместо from app import db
main_bp = Blueprint('main', __name__)
@cache.cached(timeout=60, key_prefix='index_page')
@main_bp.route('/')
@main_bp.route('/index')
def index():
    user = {'username': 'Guest'} if not current_user.is_authenticated else current_user
    posts = Post.query.order_by(Post.created_at.desc()).all()
    return render_template('index.html', title='Home', user=user, posts=posts)

@cache.cached(timeout=300, key_prefix='users_list')

@main_bp.route('/about')
def about():
    return render_template('about.html', title='About')

@main_bp.route('/chat')  # ✅ ДОБАВИТЬ ЭТОТ МАРШРУТ
def chat():
    return render_template('chat.html', title='Chat Room')

@main_bp.route('/user/<username>')
def user_profile(username):
    user = User.query.filter_by(username=username).first_or_404()
    posts = user.posts.all()
    return render_template('main/profile.html', title=user.username, user=user, posts=posts)

@main_bp.route('/users')
def users_list():
    all_users = User.query.all()
    return render_template('main/users.html', title='Users', users=all_users)


@main_bp.route('/post/<int:post_id>', methods=['GET', 'POST'])
def view_post(post_id):
    post = Post.query.get_or_404(post_id)
    form = CommentForm()
    if form.validate_on_submit():
        if not current_user.is_authenticated:
            flash('Please log in to comment.', 'warning')
            return redirect(url_for('auth.login'))

        # ПРАВИЛЬНОЕ создание комментария
        comment = Comment(
            body=form.body.data,
            user_id=current_user.id,  # ← используем user_id
            post_id=post.id
        )
        db.session.add(comment)
        db.session.commit()
        flash('Your comment has been added.', 'success')
        return redirect(url_for('main.view_post', post_id=post.id))

    comments = Comment.query.filter_by(post_id=post.id).order_by(Comment.created_at.desc()).all()
    return render_template('main/post.html', title=post.title, post=post, form=form, comments=comments)

@main_bp.route('/create_post', methods=['GET', 'POST'])
@login_required
def create_post():
    form = PostForm()
    if form.validate_on_submit():
        post = Post(title=form.title.data, body=form.body.data, user_id=current_user.id)
        db.session.add(post)
        db.session.commit()
        flash('Post created!', 'success')
        return redirect(url_for('main.index'))
    return render_template('main/create_post.html', title='New Post', form=form)

@main_bp.route('/hello/<name>')
def hello_name(name):
    return f'Hello, {name}!'

@main_bp.route('/feedback', methods=['GET', 'POST'])
def feedback():
    if request.method == 'POST':
        name = request.form.get('name')
        message = request.form.get('message')
        flash(f'Thank you {name}, we received your message.', 'info')
        return redirect(url_for('main.index'))
    return render_template('main/feedback.html')