import tkinter as tk
import random

# -------------------- Tetromino --------------------
class Tetromino:
    SHAPES = {
        'I': [[[1, 1, 1, 1]]],
        'O': [[[1, 1], [1, 1]]],
        'T': [[[0, 1, 0], [1, 1, 1]]],
        'S': [[[0, 1, 1], [1, 1, 0]]],
        'Z': [[[1, 1, 0], [0, 1, 1]]],
        'J': [[[1, 0, 0], [1, 1, 1]]],
        'L': [[[0, 0, 1], [1, 1, 1]]]
    }

    COLORS = {
        'I': 'cyan', 'O': 'yellow', 'T': 'purple',
        'S': 'green', 'Z': 'red', 'J': 'blue', 'L': 'orange'
    }

    def __init__(self, shape):
        self.shape = shape
        self.blocks = Tetromino.SHAPES[shape][0]
        self.color = Tetromino.COLORS[shape]
        self.x = 3
        self.y = 0

    def rotate(self):
        # Tidak rotasi untuk O
        if self.shape == 'O':
            return
        self.blocks = list(zip(*self.blocks[::-1]))

    def get_positions(self):
        positions = []
        for y, row in enumerate(self.blocks):
            for x, cell in enumerate(row):
                if cell:
                    positions.append((self.x + x, self.y + y))
        return positions


# -------------------- Board --------------------
class Board:
    WIDTH = 10
    HEIGHT = 20

    def __init__(self, canvas):
        self.canvas = canvas
        self.grid = [[None for _ in range(Board.WIDTH)] for _ in range(Board.HEIGHT)]
        self.current = self.new_tetromino()

    def new_tetromino(self):
        return Tetromino(random.choice(list(Tetromino.SHAPES.keys())))

    def check_collision(self, tetromino, dx=0, dy=0):
        for x, y in tetromino.get_positions():
            nx, ny = x + dx, y + dy
            if nx < 0 or nx >= Board.WIDTH or ny >= Board.HEIGHT:
                return True
            if ny >= 0 and self.grid[ny][nx] is not None:
                return True
        return False

    def place_tetromino(self):
        for x, y in self.current.get_positions():
            if y >= 0:
                self.grid[y][x] = self.current.color
        self.clear_lines()
        self.current = self.new_tetromino()

    def clear_lines(self):
        self.grid = [row for row in self.grid if None in row]
        while len(self.grid) < Board.HEIGHT:
            self.grid.insert(0, [None for _ in range(Board.WIDTH)])

    def draw(self):
        self.canvas.delete('all')
        for y in range(Board.HEIGHT):
            for x in range(Board.WIDTH):
                if self.grid[y][x]:
                    self.draw_block(x, y, self.grid[y][x])
        for x, y in self.current.get_positions():
            if y >= 0:
                self.draw_block(x, y, self.current.color)

    def draw_block(self, x, y, color):
        size = 30
        self.canvas.create_rectangle(
            x * size, y * size,
            (x + 1) * size, (y + 1) * size,
            fill=color, outline='black'
        )


# -------------------- Game --------------------
class TetrisGame:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=300, height=600)
        self.canvas.pack()
        self.board = Board(self.canvas)
        self.root.bind('<Left>', self.move_left)
        self.root.bind('<Right>', self.move_right)
        self.root.bind('<Down>', self.move_down)
        self.root.bind('<Up>', self.rotate)
        self.update()

    def update(self):
        if not self.board.check_collision(self.board.current, dy=1):
            self.board.current.y += 1
        else:
            self.board.place_tetromino()
        self.board.draw()
        self.root.after(500, self.update)

    def move_left(self, event):
        if not self.board.check_collision(self.board.current, dx=-1):
            self.board.current.x -= 1

    def move_right(self, event):
        if not self.board.check_collision(self.board.current, dx=1):
            self.board.current.x += 1

    def move_down(self, event):
        if not self.board.check_collision(self.board.current, dy=1):
            self.board.current.y += 1

    def rotate(self, event):
        old = self.board.current.blocks
        self.board.current.rotate()
        if self.board.check_collision(self.board.current):
            self.board.current.blocks = old


# -------------------- Run --------------------
if __name__ == '__main__':
    root = tk.Tk()
    root.title('Tetris OOP')
    TetrisGame(root)
    root.mainloop()
# Tetris Game using OOP principles with Tkinter