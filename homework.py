from tkinter import *

root = Tk()
root.title("Length Converter")
root.geometry("500x450")
root.resizable(False, False)

# Colors
COLORS = {
    "bg": "#2a0f0f",
    "secondary": "#3b1e1e",
    "accent": "#fa6060",
    "text": "#f1f5f9",
    "input": "#ffffff",
    "button": "#f63b3b",
    "button_hover": "#eb2525"
}

root.config(bg=COLORS["bg"])

# Reusable function
def create_label(text, size=12, color=None):
    c = color or COLORS["text"]
    return Label(root, text=text, bg=COLORS["bg"], fg=c, font=("Arial", size, "bold"))

title = create_label("Length Converter", size=28, color=COLORS["accent"])
input_label = create_label("Enter length in meters:", size=13)
entry = Entry(root, font=("Arial", 13), width=25, bg=COLORS["input"], fg="#000000", relief="flat", bd=0)
convert_button = Button(root, text="Convert to Feet", font=("Arial", 13, "bold"), bg=COLORS["button"], fg=COLORS["text"], relief="flat", bd=0, cursor="hand2", activebackground=COLORS["button_hover"], padx=25, pady=12)
result_label = Label(root, text="", bg=COLORS["secondary"], fg=COLORS["accent"], font=("Arial", 14, "bold"), padx=15, pady=15, relief="flat")

def convert_length():
    try:
        meters = float(entry.get())
        feet = meters * 3.28084
        result_label.config(text=f"{meters}m = {feet:.2f} ft", bg=COLORS["secondary"])
    except ValueError:
        result_label.config(text="Please enter a valid number", bg="#efe444")
    except:
        result_label.config(text="Error! Check your input", bg="#efdb44")

convert_button.config(command=convert_length)

# Layout
title.pack(pady=20)
input_label.pack(pady=(10, 5))
entry.pack(pady=10, padx=40)
convert_button.pack(pady=20)
result_label.pack(pady=15, padx=40, fill="x")

root.mainloop()