from tkinter import*
from functools import partial

def validation(username,password):
    print("Username :",username.get())
    print("Password :",password.get())
    return

root=Tk()
root.geometry("400x150")
root.title("Login Form")

UserLabel=Label(root,text="UserName").grid(row=0,column=0)
username=StringVar()
userentry=Entry(root,textvariable=username).grid(row=0,column=1)
passwordlabel=Label(root,text="Password")
password=StringVar()
passwordentry=Entry(root,textvariable=password,show='*').grid(row=1,column=1)
validatelogin=partial(validation,username,password)
button=Button(root,text="Login",command=validation).grid(row=4,column=0)
root.mainloop()
