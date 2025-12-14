from tkinter import *
from tkinter import messagebox

root = Tk()
root.geometry("200x200")
root.title("Virus Scanner")
root.configure(bg="#222222")

# function for virus detection alert

def msg():
        messagebox.showwarning("Alert!", "Stop! Virus Found!")

btn = Button(root, text="Scan for Virus", command=msg, font=("Arial", 12), bg="#ff4444", fg="#ffffff", activebackground="#ff2727", activeforeground="#ffffff")
btn.place(x=40, y=80)

root.mainloop()