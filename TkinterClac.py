from tkinter import *

def press(x):
    if x == "=":
        try:
            ans = str(eval(e.get()))
            e.delete(0, END)
            e.insert(0, ans)
        except:
            e.delete(0, END)
            e.insert(0, "Error")
    elif x == "C":
        e.delete(0, END)
    else:
        e.insert(END, x)

root = Tk()
root.title("Calculator")

e = Entry(root, width=20)
e.grid(row=0, column=0, columnspan=4)

buttons = [
    "7","8","9","/",
    "4","5","6","*",
    "1","2","3","-",
    "0",".","=","+",
    "C"
]

r = 1
c = 0

for b in buttons:
    Button(root, text=b, width=5, command=lambda x=b: press(x)).grid(row=r, column=c)
    c += 1
    if c == 4:
        c = 0
        r += 1

root.mainloop()
