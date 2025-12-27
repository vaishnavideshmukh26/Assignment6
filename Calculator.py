from tkinter import *

window=Tk()
window.geometry("600x600")
window.title("Calculator")
window.configure(bg="#2C2F33")
window.resizable(False, False)

e=Entry(window,
    width=20,
    font=("Arial", 22, "bold"),
    borderwidth=8,
    relief="ridge",
    justify="right",
    bg="white")
e.place(x=80,y=20)

def click(num):
    result=e.get()
    e.delete(0,END)
    e.insert(0,str(result)+str(num))

btn_style = {
    "font": ("Arial", 14, "bold"),
    "width": 6,
    "height": 2,
    "bd": 0,
    "bg": "#99AAB5",
    "fg": "black",
    "activebackground": "#7289DA"
}

b=Button(window,text="1",command=lambda :click(1),**btn_style)
b.place(x=80,y=80)

b=Button(window,text="2",command=lambda :click(2),**btn_style)
b.place(x=170,y=80)

b=Button(window,text="3",command=lambda :click(3),**btn_style)
b.place(x=250,y=80)

b=Button(window,text="4",command=lambda :click(4),**btn_style)
b.place(x=330,y=80)

b=Button(window,text="5",command=lambda :click(5),**btn_style)
b.place(x=80,y=160)
b=Button(window,text="6",command=lambda :click(6),**btn_style)
b.place(x=170,y=160)
b=Button(window,text="7",command=lambda :click(7),**btn_style)
b.place(x=250,y=160)
b=Button(window,text="8",command=lambda :click(8),**btn_style)
b.place(x=330,y=160)

b=Button(window,text="9",command=lambda :click(9),**btn_style)
b.place(x=80,y=240)
b=Button(window,text="0",command=lambda :click(0),**btn_style)
b.place(x=170,y=240)

op_style = {
    "font": ("Arial", 14, "bold"),
    "width": 6,
    "height": 2,
    "bd": 0,
    "bg": "#7289DA",
    "fg": "white"
}

def add():
    n1=e.get()
    global math
    math = "addition"
    global i
    i=int(n1)
    e.delete(0,END)


b=Button(window,text="+",command=add,**op_style)
b.place(x=250,y=240)

def sub():
    n1=e.get()
    global math
    math="subtraction"
    global i
    i=int(n1)
    e.delete(0,END)

b=Button(window,text="-",command=sub,**op_style)
b.place(x=330,y=240)

def mul():
    n1=e.get()
    global math
    math = "multiplication"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text="*",command=mul,**op_style)
b.place(x=80,y=360)

def div():
    n1=e.get()
    global math
    math = "division"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text="/",command=div,**op_style)
b.place(x=170,y=360)

def equal():
    n2=e.get()
    e.delete(0,END)
    if math =="addition":
        e.insert(0,i+int(n2))
    elif math=="subtraction":
        e.insert(0,i-int(n2))
    elif math=="multiplication":
        e.insert(0,i*int(n2))
    elif math=="division":
        e.insert(0,i/int(n2))
b=Button(window,text="=",command=equal,font=("Arial", 16, "bold"),bg="#43B581", fg="white")
b.place(x=250,y=360)

def clear():
    e.delete(0,END)

b=Button(window,text="clear",command=clear,font=("Arial", 14, "bold"),bg="#F04747", fg="white")
b.place(x=80,y=480)

mainloop()