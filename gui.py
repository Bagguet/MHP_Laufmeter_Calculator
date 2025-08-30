import tkinter as tk
from tkinter import filedialog
from docxReading import read_docx as rd

def open_file(root, textarea):
    file_path = filedialog.askopenfilename(
        title="Wybierz plik",
        filetypes=(("Pliki tekstowe", "*.docx"), ("Wszystkie pliki", "*.*"))
    )
    if file_path:
        textarea.delete(1.0, tk.END)
        textarea.insert(tk.END, rd(file_path))

def window():
    root = tk.Tk()
    root.title("MHP Laufemeter Calculator")
    root.geometry("400x400")
    root.resizable(False, False)

    textarea = tk.Text(root, height=10, width=50)
    textarea.pack(pady=20)
    
    button = tk.Button(root, text="Wybierz plik", command=lambda: open_file(root, textarea))
    button.pack(pady=20)
    
    root.mainloop()
