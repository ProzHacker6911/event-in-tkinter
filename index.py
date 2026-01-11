from tkinter import *
root=Tk()
root.title("event handler")
root.geometry("100x100")
def key_pressed(event):
    print(event.char)
root.bind("<Key>",key_pressed)
def handle_click(event):
    print("The buttton was clicked")
btn = Button(text="click me")
btn.pack()
btn.bind("<Button-1>",handle_click)
root.mainloop()