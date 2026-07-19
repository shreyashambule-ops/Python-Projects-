# importing module for GUI
import tkinter as tk
from tkinter import filedialog, messagebox

# creating basic structure
root = tk.Tk()
root.title("TEXT EDITOR APP")
root.geometry("800x600")

# creating actual text area
# creating actual text area with explicit colors
text = tk.Text(
    root, 
    wrap=tk.WORD, 
    font=("Helvetica", 20),
    bg="#2e2e2e",     
    fg="white",      
    insertbackground="white"  
)

# filling the whole area
text.pack(expand=True, fill=tk.BOTH)
text.focus_set()


# Main logic

# function 1 - new file creating
def new_file():
    text.delete("1.0", tk.END)

# function 2 - open file
def open_file():
    file_path = filedialog.askopenfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "r", encoding="utf-8") as file:
            text.delete("1.0", tk.END)
            text.insert(tk.END, file.read())

# function 3 - saving file
def save_file():
    file_path = filedialog.asksaveasfilename(
        defaultextension=".txt",
        filetypes=[("Text Files", "*.txt")]
    )

    if file_path:
        with open(file_path, "w", encoding="utf-8") as file:
            file.write(text.get("1.0", tk.END))

        messagebox.showinfo("Info", "File saved successfully")

# creating menu box
menu = tk.Menu(root)
root.config(menu=menu)

# file menu
file_menu = tk.Menu(menu)
menu.add_cascade(label="File", menu=file_menu)

file_menu.add_command(label="New", command=new_file)
file_menu.add_command(label="Open", command=open_file)
file_menu.add_command(label="Save", command=save_file)
file_menu.add_separator()
file_menu.add_command(label="Exit", command=root.quit)

# starts and keeps the window open
root.mainloop()
