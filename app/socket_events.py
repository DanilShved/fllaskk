from flask_socketio import emit, join_room, leave_room
from flask_login import current_user
from app.extensions import socketio  # вместо from app import socketio
@socketio.on('message')
def handle_message(data):
    msg = data.get('msg', '')
    room = data.get('room', 'public')
    if current_user.is_authenticated:
        sender = current_user.username
    else:
        sender = 'Anonymous'
    emit('message', {'msg': msg, 'sender': sender, 'room': room}, room=room, broadcast=True)

@socketio.on('join')
def on_join(data):
    room = data['room']
    join_room(room)
    emit('status', {'msg': f'{current_user.username} joined {room}'}, room=room)

@socketio.on('leave')
def on_leave(data):
    room = data['room']
    leave_room(room)
    emit('status', {'msg': f'{current_user.username} left {room}'}, room=room)