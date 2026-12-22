from tkinter import *
from tkinter import messagebox
from interface import Interface

login_window = Tk()
login_window.title('Connection')
login_window.geometry("285x200")

admin ={"nom":"Admin","password":"admin123"}
def verification():
    nom = nom_input.get()
    psswd = psswd_input.get()
    if nom == admin['nom'] and psswd == admin["password"]:
        nom_input.delete(0,'end')
        psswd_input.delete(0,'end')
        login_window.destroy()
        Interface.main_interface(nom)
    else :
        messagebox.showerror('connection faild','incorrecte info')

nom_label=Label(login_window,text='Nom : ',font=('',14))
nom_label.grid(row=1,column=0,padx=10,pady=10)
nom_input = Entry(login_window)
nom_input.grid(row=1,column=1,pady=10)

psswd_label=Label(login_window,text='Password : ',font=('',14))
psswd_label.grid(row=2,column=0,padx=10,pady=10)
psswd_input = Entry(login_window)
psswd_input.grid(row=2,column=1,pady=10)

btn_connecte = Button(login_window,text="Se connecter",font=('',12),command=verification)
btn_connecte.grid(row=3,column=0,columnspan=2,padx=10,pady=10)

login_window.mainloop()