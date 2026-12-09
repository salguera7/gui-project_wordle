# Gui Project X
# Randy Rosa, Saul Alguera, Khan Puang

from tkinter import *
import random
from tkinter import messagebox

root = Tk()
root.geometry("1000x1500")
root.title("Wordle")
root.config(bg="black")

# tittle
lbl1 = Label(text="WORDLE", font=("", 30), fg="cyan", bg="black")
lbl1.pack(pady=10)

llb2 = Label(text="TECH/COMPUTER", font=("", 20), fg="pink", bg="black")
llb2.pack(pady=10)

# word bank
words = [ 
    "ARRAY", "STACK", "QUEUE", "GRAPH", "CACHE",
    "TOKEN", "CLASS", "TABLE", "QUERY", "INDEX",
    "BYTES", "FLOAT", "LOOPS", "DEBUG", "LOGIC"
]

# grid
board = Frame(root, bg="#121213")
board.pack(pady=20)

tiles = []

# rows of the grid
for row in range(6):
    row_tiles = []

    #columns of the grid
    for col in range(5):
        tile = Label(
            board,
            width=4,
            height=2,
            font=("Arial", 20, "bold"),
            bg="#242424",
            fg="white",
            relief="solid",
            bd=1,
        )
        tile.grid(row=row, column=col, padx=3, pady=3)
        row_tiles.append(tile)

    tiles.append(row_tiles)

current_row = 0 
current_guess = ""
game_over = False

status = Label(root, text="", font=("Arial", 16),
               fg="white", bg="black")
status.pack(pady=10)

# tiles functionality
def handle_key(event):
    global current_guess

    if game_over:
        return
    
    # delete letter
    if event.keysym == "BackSpace":
        if current_guess:
            current_guess = current_guess[:-1]
            tiles[current_row][len(current_guess)].config(text="")
        return

    letter = event.char.upper()

    # position of the letter in the grid
    if len(letter) == 1 and "A" <= letter <= "Z" and len(current_guess) < 5:
        column = len(current_guess)
        tiles[current_row][column].config(text=letter)
        current_guess += letter

# word to guess
secret_word = random.choice(words)

# game ending function
def end_game(message):
    global current_row, current_guess, secret_word, game_over
    game_over = True

    # message when the game ends
    if messagebox.askyesno("Game over", message + "\nPlay again?"):
        current_row = 0
        current_guess = ""
        secret_word = random.choice(words)
        game_over = False

        for row in tiles:
            for tile in row:
                tile.config(text="", bg="#242424")

        status.config(text="")
        root.focus_set()
    else:
        root.destroy()

# check the guess
def check_guess():
    global current_row, current_guess

    # Ignore Enter after the game ends.
    if game_over:
        return

    # make the user enter five letters
    if len(current_guess) != 5:
        status.config(text="Enter five letters.")
        return
    status.config(text="")

    # Start with every letter marked absent.
    colors = ["#3a3a3c"] * 5

    # A mutable copy lets us track which answer letters are used.
    remaining = list(secret_word)

    # first pass, exact matches
    for i in range(5):
        if current_guess[i] == secret_word[i]:
            colors[i] = "#538d4e"       # Green
            remaining[i] = None       # This letter is used.

    # second pass, correct letters in the wrong position
    for i in range(5):
        if colors[i] == "#538d4e":
            continue

        if current_guess[i] in remaining:
            colors[i] = "#b59f3b"       # Yellow

            # use up one occurrence of this letter
            position = remaining.index(current_guess[i])
            remaining[position] = None

    # show the result on the current row
    for i in range(5):
        tiles[current_row][i].config(bg=colors[i])

    if current_guess == secret_word:
        end_game("You won! \nThe word was " + secret_word + ".")
        return

    current_row += 1
    current_guess = ""

    # max number of attempts
    if current_row == 6:
        end_game(f"The word was {secret_word}.")


root.bind("<Return>", lambda event: check_guess())
root.bind("<KeyPress>", handle_key)

root.mainloop()