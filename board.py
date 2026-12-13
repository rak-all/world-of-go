type Size = tuple[int, int]
type Color = str
type Cells = list[list[Color | None]]

class Board:
    def __init__(self, size: Size):
        self.width, self.height = size
        self.cells: Cells = []

        for y in range(self.height):
            row = []
            for x in range(self.width):
                row.append(None)
            self.cells.append(row)

    def copy(self) -> Board:
        board = Board((self.width, self.height))

        board.cells = []
        for row in self.cells:
            board.cells.append(row[:])

        return board

    def get_cell_neighbors(self, x, y) -> list:
        """повертає клітини, якими оточена клітина і які не виходять за межі дошки"""
        result = []

        for nx, ny in ((x - 1, y), (x + 1, y), (x, y - 1), (x, y + 1)):
            if 0 <= nx < self.width and 0 <= ny < self.height:
                result.append((nx, ny))

        return result

    def get_group(self, x, y) -> list:
        """повертає групу камнів одного кольору"""
        color = self.cells[y][x]
        group = [(x, y)]

        for cx, cy in group:
            for nx, ny in self.get_cell_neighbors(cx, cy):
                if self.cells[ny][nx] == color and (nx, ny) not in group:
                    group.append((nx, ny))

        return group

    def get_border_of_group(self, group) -> list:
        border = []

        for x, y in group:
            for point in self.get_cell_neighbors(x, y):
                if point not in group and point not in border:
                    border.append(point)

        return border

    def has_liberty(self, x, y) -> bool:
        """Перевірка оточення групи (якщо оточена, то треба з дошки зняти)"""
        group = self.get_group(x, y)
        for bx, by in self.get_border_of_group(group):
            if self.cells[by][bx] is None:
                return True
        return False

    def place(self, color, x, y) -> None:
        """ставить камінь і знімає захоплені камені суперника"""
        self.cells[y][x] = color

        for nx, ny in self.get_cell_neighbors(x, y):
            if self.cells[ny][nx] not in (None, color) and not self.has_liberty(nx, ny):
                for gx, gy in self.get_group(nx, ny):
                    self.cells[gy][gx] = None
