from tkinter import *

root = Tk()

Label(root, text="Hello, World!").pack()

Button(root, text="Exit", command=root.destroy).pack()

root.mainloop()
