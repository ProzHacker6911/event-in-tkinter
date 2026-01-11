from tkinter import *
from tkinter import messagebox
root=Tk()
root.title("virus detector")
root.geometry("350x350")
def msginfo():
    messagebox.showinfo("information","very good information")
btn1=Button(root,text="CLICK ME",command=msginfo)
btn1.place(x=40,y=80)
def msgwarning():
    messagebox.showwarning("alert","virus detected")
btn2=Button(root,text="CLICK ME",command=msgwarning)
btn2.place(x=40,y=100)
def msgerror():
    messagebox.showerror("error","server issues")
btn3=Button(root,text="CLICK ME",command=msgerror)
btn3.place(x=40,y=120)
def msgquestion():
    messagebox.askquestion("QUESTION","do you like this app")
btn4=Button(root,text="CLICK ME",command=msgquestion)
btn4.place(x=40,y=140)
def msgok():
    messagebox.askokcancel("ready","i am a text")
btn5=Button(root,text="CLICK ME",command=msgok)
btn5.place(x=40,y=160)
def msgyn():
    messagebox.askyesno("QUESTION","do you like this app")
btn6=Button(root,text="CLICK ME",command=msgyn)
btn6.place(x=40,y=180)
def msgrc():
    messagebox.askretrycancel("ERROR422","incompleate process")
btn7=Button(root,text="CLICK ME",command=msgrc)
btn7.place(x=40,y=180)
root.mainloop()