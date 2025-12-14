from tkinter import *

root = Tk()
root.geometry("400x300")
root.title("Event Handler")
root.configure(bg="#0088ff")

def handle_keypress(event):
    '''print the character associated to the key pressed'''
    print(event.char)

root.bind("<Key>", handle_keypress)

def handle_click(event):
    print("\nThe button was clicked!")

btn = Button(root, text="Click Me!", font=("Arial", 16), bg="#ffaa00", fg="#000000", activebackground="#ffcc00", activeforeground="#000000")
btn.pack(pady=50)

btn.bind("<Button-1>", handle_click)

root.mainloop()
