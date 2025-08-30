import tkinter as tk
from tkinter import ttk
from logic import CalculatorLogic

class Calc:
    def __init__(self, root):
        self.logic = CalculatorLogic()
        self.root = root
        self.root.title("Cliffs-Calc")
        self.root.geometry("400x900")
        self.root.update_idletasks()
        self.root.minsize(600, 600)
        self.root.maxsize(600, 1200)
        self.root.resizable(True, True)

        # Theme style setup
        self.style = ttk.Style()
        self.available_themes = self.style.theme_names()
        self.current_theme = tk.StringVar(value="clam")
        self.set_theme(self.current_theme.get())

        # Build UI components
        self.create_display()
        self.create_buttons()
        self.theme_selector()

    def set_theme(self, theme_name):
        """ calculator theme."""
        if theme_name in self.available_themes:
            self.style.theme_use(theme_name)
        else:
            self.style.theme_use("clam")

    def create_display(self):
        """Calculator display."""
        self.display_frame = ttk.Frame(self.root, padding=10)
        self.display_frame.pack(fill="x")

        self.display_var = tk.StringVar()
        self.display_entry = ttk.Entry(
            self.display_frame,
            textvariable=self.display_var,
            font=("Helvetica", 24),
            justify="right"
        )
        self.display_entry.pack(fill="x", ipady=15)
        self.display_var.set("")

    def create_buttons(self):
        """Calculator buttons."""
        button_frame = ttk.Frame(self.root, padding=10)
        button_frame.pack()

        buttons = [
            ("7", 0, 0), ("8", 0, 1), ("9", 0, 2), ("÷", 0, 3), ("C", 0, 4), ("⌫", 0, 5),
            ("4", 1, 0), ("5", 1, 1), ("6", 1, 2), ("×", 1, 3),
            ("1", 2, 0), ("2", 2, 1), ("3", 2, 2), ("-", 2, 3),
            ("0", 3, 0), (".", 3, 1), ("=", 3, 2), ("+", 3, 3),
        ]

        for (text, row, col) in buttons:
            button = ttk.Button(
                button_frame,
                text=text,
                width=5,
                command=lambda t=text: self.on_button_click(t)  # <-- Connects button to handler
            )
            button.grid(
                row=row,
                column=col,
                padx=5,
                pady=5,
                ipadx=10,
                ipady=10
            )

    def theme_selector(self):
        """dropdown for selecting themes."""
        theme_frame = ttk.Frame(self.root, padding=10)
        theme_frame.pack(fill="x", side="bottom")

        theme_label = ttk.Label(theme_frame, text="Select Theme:")
        theme_label.pack(side="left")

        theme_menu = ttk.Combobox(
            theme_frame,
            textvariable=self.current_theme,
            values=self.available_themes,
            state="readonly",
            width=15
        )
        theme_menu.pack(side="left", padx=5)
        theme_menu.bind("<<ComboboxSelected>>", lambda e: self.set_theme(self.current_theme.get()))
    
    def on_button_click(self, value):
        result = self.logic.process_input(value)
        self.display_var.set(result)
        
        

if __name__ == "__main__":
    root = tk.Tk()
    app = Calc(root)
    root.mainloop()
