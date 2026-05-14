var socket = io();
var currentRoom = 'public';

socket.on('message', function(data) {
    var log = document.getElementById('chat-log');
    log.innerHTML += '<p><strong>' + data.sender + ':</strong> ' + data.msg + '</p>';
    log.scrollTop = log.scrollHeight;
});

socket.on('status', function(data) {
    var log = document.getElementById('chat-log');
    log.innerHTML += '<em>' + data.msg + '</em><br>';
});

document.getElementById('join').onclick = function() {
    var room = document.getElementById('room').value;
    socket.emit('leave', {room: currentRoom});
    socket.emit('join', {room: room});
    currentRoom = room;
};

document.getElementById('leave').onclick = function() {
    socket.emit('leave', {room: currentRoom});
    currentRoom = null;
};

document.getElementById('send').onclick = function() {
    var msg = document.getElementById('message').value;
    if (msg && currentRoom) {
        socket.emit('message', {msg: msg, room: currentRoom});
        document.getElementById('message').value = '';
    }
};