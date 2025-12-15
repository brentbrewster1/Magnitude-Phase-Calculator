from tkinter import *
import math
import re

class MagnPhase:
    def create_button(self, text, row, column):
        btnWidget = Button(self.WidgetFrame, text=text, bd=4, bg='powder blue', font=('arial', 18, 'bold'), command = lambda: self.button_click(text))
        btnWidget.grid(row=row, column=column, padx=5, pady=5, sticky="nsew")
        self.lblDisplay3.config(text=self.str_val3, fg='grey')
        self.lblDisplay4.config(text=self.str_val4, fg='grey')

    def set_active(self, box_number):
        self.active_box = box_number
        if box_number == 1:
            self.lblDisplay1.config(bg='light yellow')
            self.lblDisplay2.config(bg='white')
        else:
            self.lblDisplay2.config(bg='light yellow')
            self.lblDisplay1.config(bg='white')

    def button_click(self,text):
        if self.active_box == 1:
            current_text = self.str_val1
            default_text = self.default_text1
            current_label = self.lblDisplay1
        else:
            current_text = self.str_val2
            default_text = self.default_text2
            current_label = self.lblDisplay2

        if current_text == default_text or current_text == "":
            current_text = ""
            current_label.config(fg='black')
        
        # CALC LOGIC (using slang)
        
        if text == "←":
            current_text = current_text[:-1]
            if current_text == "":
                current_text = default_text
                current_label.config(fg='grey')
                self.lblDisplay3.config(text=self.str_val3, fg='grey')
                self.lblDisplay4.config(text=self.str_val4, fg='grey')

        elif text == "CE": 
            current_text = ""
            current_text = default_text
            current_label.config(fg='grey')
            self.lblDisplay3.config(text=self.str_val3, fg='grey')
            self.lblDisplay4.config(text=self.str_val4, fg='grey')
        
        elif text == "C":
            self.str_val1 = self.default_text1
            self.str_val2 = self.default_text2

            self.lblDisplay1.config(text=self.default_text1, fg='grey')
            self.lblDisplay2.config(text=self.default_text2, fg='grey')
            self.lblDisplay3.config(text=self.str_val3, fg='grey')
            self.lblDisplay4.config(text=self.str_val4, fg='grey')

            return

        elif text == "=":
            try:
                if current_text != default_text:
                    sanitized_text = re.sub(r'\b0+(\d)', r'\1', current_text)
                    result = eval(sanitized_text)
                    if isinstance(result, float) and result.is_integer():
                        current_text = str(int(result))
                    else:
                        current_text = str(result)
                    current_label.config(fg='black')
            except:
                current_text = "Error!"
                current_label.config(fg='red')
            if self.active_box == 1:
                self.str_val1 = current_text
            else:
                self.str_val2 = current_text
            try:
                val1 = self.str_val1
                if val1 == self.default_text1 or val1 == "Error!" or val1 == "":
                    r = 0.0
                else:
                    r = float(val1)
                val2 = self.str_val2
                if val2 == self.default_text2 or val2 == "Error!" or val2 == "":
                    i = 0.0
                else:
                    i = float(val2)
                magnitude = math.sqrt(r**2 + i**2)
                phase = math.degrees(math.atan2(i, r))
                self.lblDisplay3.config(text=f"{magnitude:.4f}", fg='black')
                self.lblDisplay4.config(text=f"{phase:.4f}°", fg='black')
            except Exception as e:
                self.lblDisplay3.config(text="Error")
                self.lblDisplay4.config(text="Error")
        elif text == "±":
            if current_text and current_text != "Error!" and current_text != default_text:
                try:
                    if "." in current_text:
                        current_text = str(-float(current_text))
                    else:
                        current_text = str(-int(current_text))
                except:
                    current_text = "Error!"
        else:
            if current_text == "Error!":
                current_text = ""
            current_text += text
            current_label.config(fg='black')

        if self.active_box == 1:
            self.str_val1 = current_text
            self.lblDisplay1.config(text=self.str_val1)
        else:
            self.str_val2 = current_text
            self.lblDisplay2.config(text=self.str_val2)

    def __init__(self, root):
        self.root = root
        self.root.title("Magnitude & Phase Calculator")
        self.root.geometry("615x690+400+100") 
        self.root.resizable(False, False)
        self.root.config(bg="cadet blue")

        self.default_text1 = "Real Component"
        self.default_text2 = "Imag Component"
        self.default_text3 = "Magnitude"
        self.default_text4 = "Phase (deg)"


        self.str_val1 = self.default_text1
        self.str_val2 = self.default_text2
        self.str_val3 = self.default_text3
        self.str_val4 = self.default_text4
        self.active_box = 1

        self.root.rowconfigure(0, weight=1)
        self.root.columnconfigure(0, weight=1)

        self.MainFrame = Frame(self.root, bd=18, relief=RIDGE, bg='powder blue')
        self.MainFrame.grid(row=0, column=0, sticky="nsew")
        self.MainFrame.rowconfigure(0, weight=1)
        self.MainFrame.columnconfigure(0, weight=1)
        
        self.WidgetFrame = Frame(self.MainFrame, bd=18, relief=RIDGE, bg='cadet blue')
        self.WidgetFrame.grid(row=0, column=0, sticky="nsew")

        for i in range(4):
            self.WidgetFrame.columnconfigure(i, weight=1)
        for i in range(7): 
            self.WidgetFrame.rowconfigure(i, weight=1)
        
        #REAL COMPONENT
        self.lblDisplay1 = Label(self.WidgetFrame, text=self.str_val1, height=2, bg='light yellow', fg='grey', font=('arial', 20, 'bold'), anchor='e')
        self.lblDisplay1.grid(row=0, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.lblDisplay1.bind("<Button-1>", lambda e: self.set_active(1))

        #IMAG COMPONENT
        self.lblDisplay2 = Label(self.WidgetFrame, text=self.str_val2, height=2, bg='white', fg='grey', font=('arial', 20, 'bold'), anchor='e')
        self.lblDisplay2.grid(row=1, column=0, columnspan=2, padx=5, pady=5, sticky="ew")
        self.lblDisplay2.bind("<Button-1>", lambda e: self.set_active(2))

        #MAGNITUDE
        self.lblDisplay3 = Label(self.WidgetFrame, height=2, bg='white', fg='grey', font=('arial', 20, 'bold'), anchor='e')
        self.lblDisplay3.grid(row=0, column=2, columnspan=2, padx=5, pady=5, sticky="ew")

        #PHASE
        self.lblDisplay4 = Label(self.WidgetFrame, height=2, bg='white', fg='grey', font=('arial', 20, 'bold'), anchor='e')
        self.lblDisplay4.grid(row=1, column=2, columnspan=2, padx=5, pady=5, sticky="ew")
        
        #calculator buttons

        self.create_button("←", 2, 0)
        self.create_button("CE", 2, 1)
        self.create_button("C", 2, 2)
        self.create_button("±", 2, 3)

        self.create_button("7", 3, 0)
        self.create_button("8", 3, 1)
        self.create_button("9", 3, 2)
        self.create_button("+", 3, 3)

        self.create_button("4", 4, 0)
        self.create_button("5", 4, 1)
        self.create_button("6", 4, 2)
        self.create_button("-", 4, 3)
        
        self.create_button("1", 5, 0)
        self.create_button("2", 5, 1)
        self.create_button("3", 5, 2)
        self.create_button("*", 5, 3)

        self.create_button("0", 6, 0)
        self.create_button(".", 6, 1)
        self.create_button("=", 6, 2)
        self.create_button("/", 6, 3)

root = Tk()
App = MagnPhase(root)
root.mainloop()