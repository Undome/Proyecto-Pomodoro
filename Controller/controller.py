import tkinter as tk
from tkinter import END, ttk
import tkinter.messagebox as messagebox

class proyectoPomodoro ():
    def __init__(self):
        pass

    def viewFront(self):

        def pomodoro():
            pass

        def reset():
            pass

    root = tk.Tk()
    root.title("ProyectoPomodoro")
    root.geometry("600x400")
    frm = ttk.Frame(root, padding = 20)
    frm.grid(row = 0, column = 0, sticky = "nsew")
    titleView = ttk.Label(frm, text = "Pomodoro Proyect", font = ("Helvetica", 16, "bold"))
    titleView.grid(row = 0, columnspan = 2, pady = 10, padx = 175)

    startButton = ttk.Button(frm, text = "Iniciar", command = "")
    startButton.grid(row = 9, column = 0, pady = 10)
    resetButton = ttk.Button(frm, text = "Reset", command = "")
    resetButton.grid(row = 9, column = 1, pady = 10)
    salirButton = ttk.Button(frm, text = "Salir", command = root.destroy)
    salirButton.grid(row = 10, columnspan = 2, pady = 10)
    root.mainloop()