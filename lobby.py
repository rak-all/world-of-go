from dataclasses import dataclass
from flask_socketio import SocketIO
from game import Game, Size

type ClientId = str

@dataclass
class Player:
    nickname: str

@dataclass
class GameSession:
    game: Game
    black: ClientId
    white: ClientId

    def is_solo(self) -> bool:
        return self.black == self.white

    def color_of(self, sid: ClientId) -> str:
        if self.is_solo():
            return self.game.turn
        return "black" if sid == self.black else "white"


class Lobby:
    def __init__(self, socketio: SocketIO):
        self.socketio = socketio
        self.clients: dict[ClientId, Player] = {}
        self.waiting: dict[Size, ClientId] = {}
        self.games: dict[ClientId, GameSession] = {}

    def find_game(self, sid: ClientId, nickname: str, size: Size) -> None:
        self.leave(sid)
        self.clients[sid] = Player(nickname)
        opponent = self.waiting.pop(size, None)
        if opponent:
            self.start(size, opponent, sid)
        else:
            self.waiting[size] = sid
        self.send_queue()

    def play_solo(self, sid: ClientId) -> None:
        for size, sid_ in list(self.waiting.items()):
            if sid_ == sid:
                self._start_solo(size, sid)
                return

    def _start_solo(self, size: Size, sid: ClientId) -> None:
        del self.waiting[size]
        self.start(size, sid, sid)
        self.send_queue()

    def move(self, sid: ClientId, data: dict) -> str | None:
        if sid not in self.games:
            return None

        session = self.games[sid]
        game, color = session.game, session.color_of(sid)
        if data.get("pass"):
            error = game.pass_turn(color)
        else:
            error = game.play(color, data.get("x"), data.get("y"))
        if error:
            return error

        self.send_state(session)
        return None

    def disconnect(self, sid: ClientId) -> None:
        self.leave(sid)
        self.clients.pop(sid, None)
        self.send_queue()

    def send_queue(self) -> None:
        for size, sid in self.waiting.items():
            others_searches = []
            for s in self.waiting:
                if s != size:
                    others_searches.append(s)
            self.socketio.emit("searching", {"size": size, "others": others_searches}, to=sid)

    def send_state(self, session: GameSession) -> None:
        players = {
            "black": self.clients[session.black].nickname,
            "white": self.clients[session.white].nickname
        }

        for sid in {session.black, session.white}:
            state = {**session.game.to_dict(), "you": session.color_of(sid), "players": players}
            self.socketio.emit("state", state, to=sid)

    def start(self, size: Size, black: ClientId, white: ClientId) -> None:
        session = GameSession(Game(size), black, white)
        self.games[black] = self.games[white] = session #todo mb
        self.send_state(session)

    def leave(self, sid: ClientId) -> None:
        for board_size, sid_ in list(self.waiting.items()):
            if sid_ == sid:
                del self.waiting[board_size]
        session = self.games.pop(sid, None)

        if session and not session.is_solo():
            other = session.white if sid == session.black else session.black
            self.games.pop(other, None)
            self.socketio.emit("opponent_left", to=other)
