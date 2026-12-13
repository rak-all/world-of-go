import os
from flask import Flask, request
from flask_socketio import SocketIO, emit
from random import randint
from threading import Lock
from game import Size
from lobby import Lobby


SIZES: tuple[Size, ...] = ((9, 9), (13, 13), (19, 19))

app = Flask(__name__)
socketio = SocketIO(app, cors_allowed_origins=os.getenv("ORIGIN"))

lock = Lock()
lobby = Lobby(socketio)

@app.get("/")
def index():
    return app.send_static_file("index.html")


@socketio.on("find_game")
def find_game(data):
    if not isinstance(data, dict):
        return

    size = None
    for s in SIZES:
        if data.get("size") == list(s):
            size = s
    if size is None:
        return

    nickname = str(data.get("nickname", ""))[:34] or f"Гравець {randint(1, 999)}"
    with lock:
        lobby.find_game(request.sid, nickname, size)

@socketio.on("play_solo")
def play_solo():
    with lock:
        lobby.play_solo(request.sid)

@socketio.on("move")
def move(data):
    if not isinstance(data, dict):
        return

    with lock:
        error = lobby.move(request.sid, data)
        if error:
            emit("error_msg", error)

@socketio.on("disconnect")
def disconnect(reason=None):
    with lock:
        lobby.disconnect(request.sid)


if __name__ == "__main__":
    socketio.run(
        app,
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("DEBUG") == "1",
        allow_unsafe_werkzeug=True,
    )
