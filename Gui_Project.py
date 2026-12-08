#Gui Project
# Randy Rosa, Saul Alguera

import tkinter as tk
import random

root = tk.Tk()
root.title("wordle")
root.geometry("400x500")
root.config(bg="black")

# Title
title_label = tk.Label(root, text="WORDLE", font=("Helvetica", 16), bg="white", fg="#121213")
title_label.pack(pady=10)

# Grid
grid_frame = tk.Frame(root, bg="black")
grid_frame.pack(pady=10)

#list for testing
word_list=["BLOCK","SHAME","FLOCK","SHOCK","BLEED","FLOOD"]
#random word selection
word_chooser=word_list[random.randint(0,len(word_list)-1)]
curlet=list(word_chooser)

#Validation/colors
def validate():
    count=0
    for i in curlet:
        for n in current_letters:
            if n in curlet and n!=curlet[count]:
                boxes[0][count].config(bg="yellow")
            if n in curlet and n==curlet[count]:
                boxes[0][count].config(bg="green")
            if n not in curlet:
                boxes[0][count].config(bg="gray")
            if count<4:
                count+=1

def wrapper():#wrapper func
    show_guess()
    validate()

boxes = []

for row in range(6):
    row_boxes = []

    for col in range(5):
        box = tk.Label(
            grid_frame,
            text="",
            width=4,
            height=2,
            font=("Helvetica", 16),
            bg="gray",
            fg="#FFFFFF",
            relief="solid",
            borderwidth=2,
            highlightbackground="#000000",
            highlightcolor="#FFFFFF",
            
        )

        box.grid(row=row, column=col, padx=5, pady=5)
        row_boxes.append(box)

    boxes.append(row_boxes)

#box entry

current_letters = []

def handle_key(event):
    # Backspace removes the last letter
    if event.keysym == "BackSpace":
        if current_letters:
            current_letters.pop()
    # Only accept one letter at a time, up to five letters
    elif len(event.char) == 1 and event.char.isalpha() and len(current_letters) < 5:
        current_letters.append(event.char.upper())
    # Update the first row of boxes
    for col in range(5):
        letter = current_letters[col] if col < len(current_letters) else ""
        boxes[0][col].config(text=letter)

#show guess function
def show_guess():
    guess = "".join(current_letters)
    if len(guess) == 5:
        print("Your guess:", guess)
    else:
        print("Type 5 letters first.")

root.bind("<Key>", handle_key)


# Submit button
submit_button = tk.Button(
    root,
    text="Submit",
    command=wrapper,#wrapper func
    font=("Helvetica", 16),
    bg="#538D4E",
    fg="white",
    width=10
)
submit_button.pack(pady=10)

root.bind("<Return>", lambda event: wrapper())#wrapper func
print(word_chooser)

root.mainloop()