import tkinter as tk
from tkinter import messagebox
import random

class SudokuGame:
    def __init__(self, root):
        self.root = root
        self.root.title("Sudoku Game")
        self.root.geometry("500x600")
        self.root.configure(bg='#f0f0f0')
        
        # Game variables
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        self.solution = [[0 for _ in range(9)] for _ in range(9)]
        self.original_board = [[0 for _ in range(9)] for _ in range(9)]
        self.cells = {}
        self.selected_cell = None
        self.difficulty = "Easy"
        
        self.create_widgets()
        self.generate_puzzle()
        
    def create_widgets(self):
        # Title
        title_label = tk.Label(self.root, text="SUDOKU GAME", 
                              font=('Arial', 20, 'bold'), 
                              bg='#f0f0f0', fg='#333333')
        title_label.pack(pady=10)
        
        # Difficulty frame
        diff_frame = tk.Frame(self.root, bg='#f0f0f0')
        diff_frame.pack(pady=5)
        
        tk.Label(diff_frame, text="Difficulty:", font=('Arial', 12), 
                bg='#f0f0f0').pack(side=tk.LEFT)
        
        self.diff_var = tk.StringVar(value="Easy")
        diff_menu = tk.OptionMenu(diff_frame, self.diff_var, "Easy", "Medium", "Hard",
                                 command=self.change_difficulty)
        diff_menu.pack(side=tk.LEFT, padx=5)
        
        # Game frame
        self.game_frame = tk.Frame(self.root, bg='#f0f0f0')
        self.game_frame.pack(pady=10)
        
        # Create Sudoku grid
        self.create_grid()
        
        # Buttons frame
        button_frame = tk.Frame(self.root, bg='#f0f0f0')
        button_frame.pack(pady=10)
        
        tk.Button(button_frame, text="New Game", command=self.new_game,
                 font=('Arial', 12), bg='#4CAF50', fg='white',
                 relief=tk.RAISED, padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Check Solution", command=self.check_solution,
                 font=('Arial', 12), bg='#2196F3', fg='white',
                 relief=tk.RAISED, padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        tk.Button(button_frame, text="Solve", command=self.solve_puzzle,
                 font=('Arial', 12), bg='#FF9800', fg='white',
                 relief=tk.RAISED, padx=20, pady=5).pack(side=tk.LEFT, padx=5)
        
        # Instructions
        instructions = tk.Label(self.root, 
                              text="Click on a cell and type a number (1-9)\nPress Delete to clear a cell",
                              font=('Arial', 10), bg='#f0f0f0', fg='#666666')
        instructions.pack(pady=5)
        
    def create_grid(self):
        # Create 9x9 grid of entry widgets
        for i in range(9):
            for j in range(9):
                # Create frame for each cell
                cell_frame = tk.Frame(self.game_frame, bg='black', bd=1)
                cell_frame.grid(row=i, column=j, padx=1, pady=1, sticky="nsew")
                
                # Create entry widget
                cell = tk.Entry(cell_frame, width=3, font=('Arial', 16, 'bold'),
                               justify='center', bg='white')
                cell.pack(expand=True, fill='both', padx=1, pady=1)
                
                # Bind events
                cell.bind('<Button-1>', lambda e, row=i, col=j: self.select_cell(row, col))
                cell.bind('<Key>', lambda e, row=i, col=j: self.on_key_press(e, row, col))
                
                # Store reference
                self.cells[(i, j)] = cell
                
                # Highlight 3x3 boxes
                if (i // 3 + j // 3) % 2 == 0:
                    cell.configure(bg='#f8f8f8')
        
        # Configure grid weights
        for i in range(9):
            self.game_frame.grid_rowconfigure(i, weight=1)
            self.game_frame.grid_columnconfigure(i, weight=1)
    
    def select_cell(self, row, col):
        # Deselect previous cell
        if self.selected_cell:
            prev_row, prev_col = self.selected_cell
            self.cells[(prev_row, prev_col)].configure(bg='white')
            if (prev_row // 3 + prev_col // 3) % 2 == 0:
                self.cells[(prev_row, prev_col)].configure(bg='#f8f8f8')
        
        # Select new cell
        self.selected_cell = (row, col)
        self.cells[(row, col)].configure(bg='#e3f2fd')
        self.cells[(row, col)].focus()
    
    def on_key_press(self, event, row, col):
        if event.char in '123456789':
            # Valid number input
            self.cells[(row, col)].delete(0, tk.END)
            self.cells[(row, col)].insert(0, event.char)
            self.board[row][col] = int(event.char)
            return 'break'
        elif event.keysym == 'Delete' or event.keysym == 'BackSpace':
            # Clear cell
            self.cells[(row, col)].delete(0, tk.END)
            self.board[row][col] = 0
            return 'break'
        else:
            # Ignore other keys
            return 'break'
    
    def change_difficulty(self, value):
        self.difficulty = value
        self.new_game()
    
    def generate_puzzle(self):
        # Generate a solved Sudoku board
        self.generate_solution()
        
        # Copy solution
        self.solution = [row[:] for row in self.board]
        
        # Remove numbers based on difficulty
        cells_to_remove = {"Easy": 40, "Medium": 50, "Hard": 60}
        remove_count = cells_to_remove.get(self.difficulty, 40)
        
        # Create puzzle by removing numbers
        positions = [(i, j) for i in range(9) for j in range(9)]
        random.shuffle(positions)
        
        for i, j in positions[:remove_count]:
            self.board[i][j] = 0
        
        # Store original board
        self.original_board = [row[:] for row in self.board]
        
        # Update display
        self.update_display()
    
    def generate_solution(self):
        # Simple Sudoku generation using backtracking
        self.board = [[0 for _ in range(9)] for _ in range(9)]
        
        # Fill diagonal 3x3 boxes first
        for i in range(0, 9, 3):
            self.fill_box(i, i)
        
        # Solve the rest
        self.solve_board()
    
    def fill_box(self, row, col):
        numbers = list(range(1, 10))
        random.shuffle(numbers)
        for i in range(3):
            for j in range(3):
                self.board[row + i][col + j] = numbers.pop()
    
    def solve_board(self):
        # Find empty cell
        empty = self.find_empty()
        if not empty:
            return True
        
        row, col = empty
        
        # Try numbers 1-9
        for num in range(1, 10):
            if self.is_valid(row, col, num):
                self.board[row][col] = num
                
                if self.solve_board():
                    return True
                
                self.board[row][col] = 0
        
        return False
    
    def find_empty(self):
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    return (i, j)
        return None
    
    def is_valid(self, row, col, num):
        # Check row
        for j in range(9):
            if self.board[row][j] == num:
                return False
        
        # Check column
        for i in range(9):
            if self.board[i][col] == num:
                return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(box_row, box_row + 3):
            for j in range(box_col, box_col + 3):
                if self.board[i][j] == num:
                    return False
        
        return True
    
    def update_display(self):
        for i in range(9):
            for j in range(9):
                cell = self.cells[(i, j)]
                cell.delete(0, tk.END)
                
                if self.board[i][j] != 0:
                    cell.insert(0, str(self.board[i][j]))
                    
                    # Make original numbers bold and non-editable
                    if self.original_board[i][j] != 0:
                        cell.configure(font=('Arial', 16, 'bold'), fg='black', state='readonly')
                    else:
                        cell.configure(font=('Arial', 16), fg='blue', state='normal')
    
    def new_game(self):
        self.generate_puzzle()
        self.selected_cell = None
    
    def check_solution(self):
        # Check if board is complete
        for i in range(9):
            for j in range(9):
                if self.board[i][j] == 0:
                    messagebox.showwarning("Incomplete", "Please fill all cells before checking!")
                    return
        
        # Check if solution is correct
        for i in range(9):
            for j in range(9):
                if self.board[i][j] != self.solution[i][j]:
                    messagebox.showerror("Incorrect", "Your solution is incorrect!")
                    return
        
        messagebox.showinfo("Congratulations!", "You solved the puzzle correctly!")
    
    def solve_puzzle(self):
        # Fill in the solution
        self.board = [row[:] for row in self.solution]
        self.update_display()
        messagebox.showinfo("Solved", "Puzzle solved!")

def main():
    root = tk.Tk()
    game = SudokuGame(root)
    root.mainloop()

if __name__ == "__main__":
    main() 