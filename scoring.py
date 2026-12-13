from board import Board, Color

KOMI = 6.5 # фора білому кольору

def get_territory_owner(board: Board, area) -> Color | None:
    """визначення власника території"""
    colors = set()
    for x, y in board.get_border_of_group(area):
        colors.add(board.cells[y][x])
    if len(colors) == 1:
        return colors.pop()
    return None


def score(board: Board) -> dict:
    #TODO не знає про фортеці, каміння на території супротивника та не рахує полонені камні!!!

    total = {"black": 0, "white": KOMI}
    seen_cells = set()

    for y in range(board.height):
        for x in range(board.width):
            stone = board.cells[y][x]
            if stone:
                total[stone] += 1
            elif (x, y) not in seen_cells:
                area = board.get_group(x, y)
                seen_cells.update(area)
                owner = get_territory_owner(board, area)
                if owner:
                    total[owner] += len(area)

    return total
