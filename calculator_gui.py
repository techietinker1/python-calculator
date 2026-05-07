"""
Python Calculator with GUI using tkinter
"""

import tkinter as tk
from tkinter import messagebox

class CalculatorApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Python Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        
        # Variable to store the expression
        self.expression = tk.StringVar()
        
        # Create GUI elements
        self.create_widgets()
    
    def create_widgets(self):
        """Create calculator widgets"""
        # Display screen
        display_frame = tk.Frame(self.root)
        display_frame.pack(pady=10)
        
        display = tk.Entry(
            display_frame,
            textvar=self.expression,
            font=("Arial", 20),
            width=20,
            justify="right",
            state="readonly",
            relief=tk.SUNKEN,
            bd=2
        )
        display.pack()
        
        # Buttons frame
        button_frame = tk.Frame(self.root)
        button_frame.pack(pady=10)
        
        # Define buttons
        buttons = [
            ['7', '8', '9', '/'],
            ['4', '5', '6', '*'],
            ['1', '2', '3', '-'],
            ['0', '.', '=', '+'],
            ['C', 'Del', '√', '^']
        ]
        
        for row in buttons:
            row_frame = tk.Frame(button_frame)
            row_frame.pack()
            
            for btn_text in row:
                btn = tk.Button(
                    row_frame,
                    text=btn_text,
                    font=("Arial", 18),
                    width=8,
                    height=2,
                    command=lambda x=btn_text: self.on_button_click(x)
                )
                btn.pack(side=tk.LEFT, padx=2, pady=2)
    
    def on_button_click(self, char):
        """Handle button clicks"""
        current = self.expression.get()
        
        if char == 'C':
            # Clear the display
            self.expression.set('')
        
        elif char == 'Del':
            # Delete last character
            self.expression.set(current[:-1])
        
        elif char == '=':
            # Calculate the result
            try:
                # Replace ^ with ** for power operation
                result = eval(current.replace('^', '**'))
                self.expression.set(result)
            except Exception as e:
                messagebox.showerror("Error", "Invalid expression")
                self.expression.set('')
        
        elif char == '√':
            # Square root
            try:
                result = float(current) ** 0.5
                self.expression.set(result)
            except:
                messagebox.showerror("Error", "Invalid number for square root")
                self.expression.set('')
        
        else:
            # Append character to expression
            self.expression.set(current + char)

def main():
    root = tk.Tk()
    app = CalculatorApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
