# Sudoku Game

A complete Sudoku game built with Python and tkinter.

## Features

- **Interactive GUI**: Click on cells and type numbers to play
- **Three Difficulty Levels**: Easy, Medium, and Hard
- **Auto-Generation**: Puzzles are automatically generated with different difficulty levels
- **Solution Checking**: Verify if your solution is correct
- **Auto-Solve**: Get the complete solution if you're stuck
- **Visual Feedback**: Selected cells are highlighted, original numbers are bold

## How to Play

1. **Run the Game**: Execute `python sudoku_game.py`
2. **Select Difficulty**: Choose from Easy, Medium, or Hard from the dropdown menu
3. **Fill the Grid**: 
   - Click on any empty cell
   - Type a number (1-9)
   - Press Delete or Backspace to clear a cell
4. **Check Your Solution**: Click "Check Solution" to verify if you're correct
5. **Get Help**: Click "Solve" to see the complete solution
6. **New Game**: Click "New Game" to start a fresh puzzle

## Game Rules

- Fill the 9x9 grid so that each row, column, and 3x3 box contains the numbers 1-9 exactly once
- Original numbers (in bold) cannot be changed
- Your numbers (in blue) can be modified

## Requirements

- Python 3.x
- tkinter (usually comes with Python)

## Running the Game

```bash
python sudoku_game.py
```

## Controls

- **Mouse**: Click to select cells
- **Keyboard**: Type 1-9 to enter numbers, Delete/Backspace to clear
- **Buttons**: 
  - New Game: Start a new puzzle
  - Check Solution: Verify your answer
  - Solve: Show complete solution

Enjoy playing Sudoku! 