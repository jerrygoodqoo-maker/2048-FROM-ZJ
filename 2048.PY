import tkinter as tk
import random

SIZE = 4

# 配色表（藍灰色簡潔風）
COLORS = {
    0: "#3a3a4d",
    2: "#d0e1ff",
    4: "#a3c4ff",
    8: "#77aaff",
    16: "#4d8aff",
    32: "#2666ff",
    64: "#0044ff",
    128: "#0033cc",
    256: "#002299",
    512: "#001166",
    1024: "#000044",
    2048: "#000022",
}

class Game2048:
    def __init__(self, root):
        self.root = root
        self.root.title("2048 FROM ZJ")
        self.grid = [[0]*SIZE for _ in range(SIZE)]
        self.score = 0

        self.frame = tk.Frame(root, bg="#2e2e3e", bd=5)
        self.frame.pack(padx=10, pady=10)

        # 建立格子
        self.cells = []
        for i in range(SIZE):
            row = []
            for j in range(SIZE):
                cell = tk.Label(
                    self.frame,
                    text="",
                    bg=COLORS[0],
                    fg="#000",
                    font=("Arial", 24, "bold"),
                    width=4,
                    height=2,
                    relief="ridge",
                    borderwidth=2
                )
                cell.grid(row=i, column=j, padx=5, pady=5)
                row.append(cell)
            self.cells.append(row)

        self.score_label = tk.Label(root, text=f"分數: {self.score}", font=("Arial", 16))
        self.score_label.pack(pady=5)

        self.restart_btn = tk.Button(root, text="重新開始", command=self.restart_game)
        self.restart_btn.pack()

        # 初始化
        self.spawn()
        self.spawn()
        self.update_ui()

        # 鍵盤綁定
        self.root.bind("<Up>", lambda e: self.move("up"))
        self.root.bind("<Down>", lambda e: self.move("down"))
        self.root.bind("<Left>", lambda e: self.move("left"))
        self.root.bind("<Right>", lambda e: self.move("right"))

    def spawn(self):
        empty = [(i,j) for i in range(SIZE) for j in range(SIZE) if self.grid[i][j]==0]
        if empty:
            i,j = random.choice(empty)
            self.grid[i][j] = 2 if random.random()<0.9 else 4

    def compress(self, row):
        new_row = [i for i in row if i != 0]
        new_row += [0]*(SIZE - len(new_row))
        return new_row

    def merge(self, row):
        for i in range(SIZE-1):
            if row[i]!=0 and row[i]==row[i+1]:
                row[i]*=2
                self.score += row[i]
                row[i+1]=0
        return row

    def reverse(self,row):
        return row[::-1]

    def transpose(self):
        self.grid = [list(row) for row in zip(*self.grid)]

    def move_left(self):
        self.grid = [self.compress(self.merge(self.compress(row))) for row in self.grid]

    def move_right(self):
        self.grid = [self.reverse(self.compress(self.merge(self.compress(self.reverse(row))))) for row in self.grid]

    def move_up(self):
        self.transpose()
        self.move_left()
        self.transpose()

    def move_down(self):
        self.transpose()
        self.move_right()
        self.transpose()

    def move(self, direction):
        prev = [row[:] for row in self.grid]

        if direction=="up": self.move_up()
        elif direction=="down": self.move_down()
        elif direction=="left": self.move_left()
        elif direction=="right": self.move_right()

        if prev != self.grid:
            self.spawn()
            self.update_ui()
            if not self.can_move():
                self.game_over()

    def can_move(self):
        for i in range(SIZE):
            for j in range(SIZE):
                if self.grid[i][j]==0:
                    return True
                if i<SIZE-1 and self.grid[i][j]==self.grid[i+1][j]:
                    return True
                if j<SIZE-1 and self.grid[i][j]==self.grid[i][j+1]:
                    return True
        return False

    def update_ui(self):
        for i in range(SIZE):
            for j in range(SIZE):
                value = self.grid[i][j]
                self.cells[i][j].config(
                    text=str(value) if value!=0 else "",
                    bg=COLORS.get(value, "#000")
                )
        self.score_label.config(text=f"分數: {self.score}")

    def restart_game(self):
        self.grid = [[0]*SIZE for _ in range(SIZE)]
        self.score = 0
        self.spawn()
        self.spawn()
        self.update_ui()

    def game_over(self):
        over = tk.Toplevel(self.root)
        over.title("遊戲結束 😭")
        tk.Label(over, text=f"遊戲結束！你的分數是 {self.score}", font=("Arial", 16)).pack(padx=20, pady=20)
        tk.Button(over, text="再玩一次", command=lambda:[over.destroy(), self.restart_game()]).pack(pady=5)
        tk.Button(over, text="退出", command=self.root.destroy).pack(pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    Game2048(root)
    root.mainloop()
