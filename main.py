from tkinter import *


window=Tk()
window.title('Getting Started With Widgets')
window.geometry('400x300')

lbl=Label(text="This app helps you find the product of two numbers",  fg="white",bg="black", height=1,width=300)

no_lbl=Label(text="enter the first number" ,fg="black", bg="white")
no_entry=Entry()

no1_lbl=Label(text="enter the second number" ,fg="black", bg="white")
no1_entry=Entry()

def display():
    product= (int(no_entry.get())*int(no1_entry.get()))
    global message
    message="The required product of the given numbers is: "

    text_box.insert(END, message)
    text_box.insert(END, product)

text_box=Text(height=2)

btn=Button(text="begin",command=display , height=1,bg="#C30E0E", fg="white")

lbl.pack()
no_lbl.pack()
no_entry.pack()
no1_lbl.pack()
no1_entry.pack()
btn.pack()
text_box.pack()

window.mainloop()