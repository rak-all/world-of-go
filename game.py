from board import Board, Color, Size
from scoring import score

class Game:
    def __init__(self, size: Size):
        self.size: Size = size
        self.board: Board = Board(size)
        self.turn: Color = "black"
        self.passes: int = 0
        self.over: bool = False

        self.history: set[str] = set()
        self.history.add(str(self.board.cells))

    def _try_move(self, color, x, y) -> tuple:
        if type(x) is not int or type(y) is not int:
            return None, "Некоректні координати!"

        if not (0 <= x < self.board.width and 0 <= y < self.board.height):
            return None, "Поза дошкою!"

        if self.board.cells[y][x]:
            return None, "Пункт зайнятий!"

        board = self.board.copy()
        board.place(color, x, y)

        if not board.has_liberty(x, y):
            return None, "Самогубство заборонене!"

        if str(board.cells) in self.history: #TODO test
            return None, "Правило ко!"

        return board, None

    def _check_turn(self, color) -> str | None:
        if self.over:
            return "Гру закінчено"
        if color != self.turn:
            return "Не ваш хід"
        return None

    def _next_turn(self):
        self.turn = "white" if self.turn == "black" else "black"

    def play(self, color, x, y) -> str | None:
        error = self._check_turn(color)
        if error:
            return error

        board, error = self._try_move(color, x, y)
        if error:
            return error

        self.board = board
        self.history.add(str(board.cells))
        self.passes = 0
        self._next_turn()
        return None

    def pass_turn(self, color) -> str | None:
        error = self._check_turn(color)
        if error:
            return error

        self.passes += 1
        self.over = self.passes == 2
        self._next_turn()
        return None

    def to_dict(self):
        return {
            "size": self.size,
            "board": self.board.cells,
            "turn": self.turn,
            "passed": self.passes > 0,
            "over": self.over,
            "score": score(self.board) if self.over else None
        }
