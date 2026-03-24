import tkinter as tk
from tkinter import font

# Color scheme
BG_COLOR = "#1A1A2E"
CELL_COLOR = "#16213E"
CELL_HOVER = "#0F3460"
X_COLOR = "#E94560"
O_COLOR = "#00B4D8"
WIN_COLOR = "#FFD700"
TEXT_COLOR = "#EAEAEA"
BTN_COLOR = "#0F3460"
BTN_HOVER = "#E94560"

class TicTacToe:
    def __init__(self, root):
        self.root = root
        self.root.title("Tic Tac Toe")
        self.root.configure(bg=BG_COLOR)
        self.root.resizable(False, False)

        self.current_player = "X"
        self.board = [""] * 9
        self.game_over = False
        self.buttons = []

        self.title_font = font.Font(family="Helvetica", size=20, weight="bold")
        self.status_font = font.Font(family="Helvetica", size=14)
        self.cell_font = font.Font(family="Helvetica", size=36, weight="bold")
        self.btn_font = font.Font(family="Helvetica", size=12, weight="bold")

        self._build_ui()

    def _build_ui(self):
        title = tk.Label(self.root, text="Tic Tac Toe", font=self.title_font,
                         bg=BG_COLOR, fg=TEXT_COLOR)
        title.pack(pady=(20, 5))

        self.status_var = tk.StringVar(value="Player X's Turn")
        self.status_label = tk.Label(self.root, textvariable=self.status_var,
                                     font=self.status_font, bg=BG_COLOR, fg=X_COLOR)
        self.status_label.pack(pady=(0, 15))

        grid_frame = tk.Frame(self.root, bg=BG_COLOR)
        grid_frame.pack(padx=20)

        for i in range(9):
            btn = tk.Button(
                grid_frame,
                text="",
                font=self.cell_font,
                width=3,
                height=1,
                bg=CELL_COLOR,
                fg=TEXT_COLOR,
                activebackground=CELL_HOVER,
                activeforeground=TEXT_COLOR,
                relief="flat",
                bd=0,
                cursor="hand2",
                command=lambda idx=i: self.on_click(idx)
            )
            btn.grid(row=i // 3, column=i % 3, padx=6, pady=6, ipadx=10, ipady=10)
            btn.bind("<Enter>", lambda e, b=btn: self._on_hover(b, True))
            btn.bind("<Leave>", lambda e, b=btn: self._on_hover(b, False))
            self.buttons.append(btn)

        self.restart_btn = tk.Button(
            self.root, text="↺  Play Again",
            font=self.btn_font,
            bg=BTN_COLOR, fg=TEXT_COLOR,
            activebackground=BTN_HOVER,
            activeforeground=TEXT_COLOR,
            relief="flat", bd=0,
            padx=20, pady=8,
            cursor="hand2",
            command=self.restart
        )
        self.restart_btn.pack(pady=20)
        self.restart_btn.bind("<Enter>", lambda e: self.restart_btn.config(bg=BTN_HOVER))
        self.restart_btn.bind("<Leave>", lambda e: self.restart_btn.config(bg=BTN_COLOR))

    def _on_hover(self, btn, entering):
        if btn["text"] == "" and not self.game_over:
            btn.config(bg=CELL_HOVER if entering else CELL_COLOR)

    def on_click(self, idx):
        if self.board[idx] != "" or self.game_over:
            return

        self.board[idx] = self.current_player
        color = X_COLOR if self.current_player == "X" else O_COLOR
        self.buttons[idx].config(text=self.current_player, fg=color, bg=CELL_COLOR)

        winner_combo = self._check_winner()
        if winner_combo:
            self.game_over = True
            for i in winner_combo:
                self.buttons[i].config(bg=WIN_COLOR, fg=BG_COLOR)
            self.status_var.set(f"🎉 Player {self.current_player} Wins!")
            self.status_label.config(fg=WIN_COLOR)
        elif "" not in self.board:
            self.game_over = True
            self.status_var.set("It's a Draw!")
            self.status_label.config(fg=TEXT_COLOR)
        else:
            self.current_player = "O" if self.current_player == "X" else "X"
            next_color = X_COLOR if self.current_player == "X" else O_COLOR
            self.status_var.set(f"Player {self.current_player}'s Turn")
            self.status_label.config(fg=next_color)

    def _check_winner(self):
        combos = [
            [0, 1, 2], [3, 4, 5], [6, 7, 8],
            [0, 3, 6], [1, 4, 7], [2, 5, 8],
            [0, 4, 8], [2, 4, 6]
        ]
        for combo in combos:
            a, b, c = combo
            if self.board[a] == self.board[b] == self.board[c] != "":
                return combo
        return None

    def restart(self):
        self.board = [""] * 9
        self.current_player = "X"
        self.game_over = False
        for btn in self.buttons:
            btn.config(text="", bg=CELL_COLOR, fg=TEXT_COLOR)
        self.status_var.set("Player X's Turn")
        self.status_label.config(fg=X_COLOR)


if __name__ == "__main__":
    root = tk.Tk()
    app = TicTacToe(root)
    root.mainloop()
