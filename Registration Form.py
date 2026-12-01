from tkinter import*

root=Tk()

root.geometry("500x500")

root.title("Registration Form")

label0=Label(root,text="Registration Form",width=20,font=("bold",20))
label0.place(x=90,y=53)

label1=Label(root,text="Full Name",width=20,font=("bold",10))
label1.place(x=80,y=130)
entry1=Entry(root)
entry1.place(x=240,y=130)

label2=Label(root,text="Mobile No.",width=20,font=("bold",10))
label2.place(x=68,y=180)
entry2=Entry(root)
entry2.place(x=240,y=180)

label3=Label(root,text="Gender",width=20,font=("bold",10))
label3.place(x=70,y=230)
entry3=Entry(root)
entry3.place(x=240,y=230)

label4=Label(root,text="Age",width=20,font=("bold",10))
label4.place(x=70,y=280)
entry4=Entry(root)
entry4.place(x=240,y=280)

Button(root,text="Submit",width=20,bg="red",fg="white").place(x=180,y=380)

root.mainloop()