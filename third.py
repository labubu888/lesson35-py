from tkinter import *
from tkinter import messagebox


root = Tk()
root.geometry('200x200')





def msg():
    messagebox.showerror("alert","stop! the message did not reach your friend.")
    
button = Button(root, text="text your friend", command=msg)
button.place(x=40, y=80)

root.mainloop()