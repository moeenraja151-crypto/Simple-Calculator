import tkinter as tk
from tkinter import font
import math

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x600")
        self.root.resizable(False, False)
        self.root.configure(bg="#2b2b2b")
        
        # Variables
        self.current = ""
        self.memory = 0
        self.operation = None
        self.reset_display = False
        
        # Fonts
        self.display_font = font.Font(family="Arial", size=32, weight="bold")
        self.button_font = font.Font(family="Arial", size=18, weight="bold")
        
        self.create_display()
        self.create_buttons()
        
        # Keyboard bindings
        self.root.bind('<Key>', self.keyboard_input)
        self.root.focus_set()
    
    def create_display(self):
        """Create the display area"""
        display_frame = tk.Frame(self.root, bg="#2b2b2b", pady=20)
        display_frame.pack(fill=tk.X)
        
        self.display = tk.Label(
            display_frame,
            text="0",
            font=self.display_font,
            fg="#ffffff",
            bg="#1a1a1a",
            anchor="e",
            padx=20,
            pady=20,
            relief=tk.FLAT,
            bd=0
        )
        self.display.pack(fill=tk.X, padx=20)
    
    def create_buttons(self):
        """Create all calculator buttons"""
        button_frame = tk.Frame(self.root, bg="#2b2b2b")
        button_frame.pack(expand=True, fill=tk.BOTH, padx=20, pady=10)
        
        # Button layout
        buttons = [
            ('MC', 0, 0), ('MR', 0, 1), ('M+', 0, 2), ('M-', 0, 3), ('/', 0, 4),
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('%', 1, 3), ('×', 1, 4),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('√', 2, 3), ('-', 2, 4),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('x²', 3, 3), ('+', 3, 4),
            ('0', 4, 0), ('.', 4, 1), ('⌫', 4, 2), ('C', 4, 3), ('=', 4, 4)
        ]
        
        for text, row, col in buttons:
            self.create_button(button_frame, text, row, col)
    
    def create_button(self, parent, text, row, col):
        """Create a single button with styling"""
        # Determine button color based on type
        if text in ['=', '+', '-', '×', '/']:
            bg_color = "#ff9500"
            fg_color = "#ffffff"
        elif text in ['C', '⌫']:
            bg_color = "#505050"
            fg_color = "#ffffff"
        elif text in ['MC', 'MR', 'M+', 'M-', '%', '√', 'x²']:
            bg_color = "#404040"
            fg_color = "#ffffff"
        else:  # Numbers
            bg_color = "#333333"
            fg_color = "#ffffff"
        
        button = tk.Button(
            parent,
            text=text,
            font=self.button_font,
            bg=bg_color,
            fg=fg_color,
            activebackground="#606060",
            activeforeground="#ffffff",
            relief=tk.FLAT,
            bd=0,
            padx=5,
            pady=15,
            command=lambda t=text: self.button_click(t)
        )
        
        # Configure grid
        if text == '0':
            button.grid(row=row, column=col, columnspan=2, sticky="nsew", padx=2, pady=2)
        else:
            button.grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
        
        # Configure grid weights
        parent.grid_columnconfigure(col, weight=1)
        parent.grid_rowconfigure(row, weight=1)
        
        # Add hover effects
        button.bind('<Enter>', lambda e, b=button, c=bg_color: b.configure(bg=self.lighten_color(c)))
        button.bind('<Leave>', lambda e, b=button, c=bg_color: b.configure(bg=c))
    
    def lighten_color(self, color):
        """Lighten a color for hover effect"""
        if color == "#ff9500":
            return "#ffb143"
        elif color == "#505050":
            return "#707070"
        elif color == "#404040":
            return "#606060"
        elif color == "#333333":
            return "#535353"
        return color
    
    def button_click(self, text):
        """Handle button clicks"""
        try:
            if text.isdigit() or text == '.':
                self.handle_number(text)
            elif text in ['+', '-', '×', '/']:
                self.handle_operation(text)
            elif text == '=':
                self.calculate_result()
            elif text == 'C':
                self.clear_all()
            elif text == '⌫':
                self.backspace()
            elif text == '√':
                self.square_root()
            elif text == 'x²':
                self.square()
            elif text == '%':
                self.percentage()
            elif text == 'MC':
                self.memory_clear()
            elif text == 'MR':
                self.memory_recall()
            elif text == 'M+':
                self.memory_add()
            elif text == 'M-':
                self.memory_subtract()
        except:
            self.display.config(text="Error")
    
    def handle_number(self, number):
        """Handle number input"""
        if self.reset_display:
            self.current = ""
            self.reset_display = False
        
        if number == '.' and '.' in self.current:
            return
        
        self.current += number
        self.update_display()
    
    def handle_operation(self, op):
        """Handle operation input"""
        if self.current and not self.reset_display:
            if self.operation:
                self.calculate_result()
            
            self.operation = op
            self.previous = self.current
            self.reset_display = True
    
    def calculate_result(self):
        """Calculate the result"""
        if self.operation and self.current and self.previous:
            try:
                prev = float(self.previous)
                current = float(self.current)
                
                if self.operation == '+':
                    result = prev + current
                elif self.operation == '-':
                    result = prev - current
                elif self.operation == '×':
                    result = prev * current
                elif self.operation == '/':
                    if current == 0:
                        self.display.config(text="Error")
                        return
                    result = prev / current
                
                # Format result
                if result == int(result):
                    result = int(result)
                
                self.current = str(result)
                self.operation = None
                self.reset_display = True
                self.update_display()
            except:
                self.display.config(text="Error")
    
    def clear_all(self):
        """Clear all values"""
        self.current = ""
        self.operation = None
        self.previous = ""
        self.reset_display = False
        self.display.config(text="0")
    
    def backspace(self):
        """Remove last character"""
        if self.current and not self.reset_display:
            self.current = self.current[:-1]
            if not self.current:
                self.current = "0"
                self.reset_display = True
            self.update_display()
    
    def square_root(self):
        """Calculate square root"""
        if self.current:
            try:
                value = float(self.current)
                if value < 0:
                    self.display.config(text="Error")
                    return
                result = math.sqrt(value)
                if result == int(result):
                    result = int(result)
                self.current = str(result)
                self.reset_display = True
                self.update_display()
            except:
                self.display.config(text="Error")
    
    def square(self):
        """Calculate square"""
        if self.current:
            try:
                value = float(self.current)
                result = value * value
                if result == int(result):
                    result = int(result)
                self.current = str(result)
                self.reset_display = True
                self.update_display()
            except:
                self.display.config(text="Error")
    
    def percentage(self):
        """Calculate percentage"""
        if self.current:
            try:
                value = float(self.current)
                result = value / 100
                self.current = str(result)
                self.reset_display = True
                self.update_display()
            except:
                self.display.config(text="Error")
    
    def memory_clear(self):
        """Clear memory"""
        self.memory = 0
    
    def memory_recall(self):
        """Recall from memory"""
        self.current = str(self.memory)
        self.reset_display = True
        self.update_display()
    
    def memory_add(self):
        """Add to memory"""
        if self.current:
            try:
                self.memory += float(self.current)
            except:
                pass
    
    def memory_subtract(self):
        """Subtract from memory"""
        if self.current:
            try:
                self.memory -= float(self.current)
            except:
                pass
    
    def update_display(self):
        """Update the display"""
        if not self.current:
            self.display.config(text="0")
        else:
            # Limit display length
            display_text = self.current
            if len(display_text) > 12:
                display_text = "{:.6e}".format(float(display_text))
            self.display.config(text=display_text)
    
    def keyboard_input(self, event):
        """Handle keyboard input"""
        key = event.char
        if key.isdigit() or key == '.':
            self.button_click(key)
        elif key == '+':
            self.button_click('+')
        elif key == '-':
            self.button_click('-')
        elif key == '*':
            self.button_click('×')
        elif key == '/':
            self.button_click('/')
        elif key == '\r':  # Enter key
            self.button_click('=')
        elif event.keysym == 'BackSpace':
            self.button_click('⌫')
        elif event.keysym == 'Escape':
            self.button_click('C')

def main():
    root = tk.Tk()
    calculator = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()