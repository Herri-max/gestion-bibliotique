from tkinter import *
from Gestion_livres_interface import Livre_interface
from Gestion_emploies_interface import Employe_interface


def cleaner(frame):
    for widget in frame.winfo_children():
        widget.destroy()


class Interface():
    def main_interface(nom):
        root = Tk()
        root.title('Gestion de bibliotique')
        root.geometry("300x600")


        def gestion_livres():
            btn_gest_livres.config(state=DISABLED)
            btn_gest_emploies.config(state=NORMAL)
            cleaner(t)
            Livre_interface(t)


        def gestion_emploies():
            btn_gest_emploies.config(state=DISABLED)
            btn_gest_livres.config(state=NORMAL)
            cleaner(t)
            Employe_interface(t)


        principal_title = Label(root,text="Hello "+nom,font=('Helvitica',13))
        principal_title.grid(row=0,column=0,columnspan=4)

        btn_gest_livres = Button(root,text='Gestion des livres',command=gestion_livres )
        btn_gest_livres.grid(row=1,column=0,columnspan=2,padx=10,pady=5)

        btn_gest_emploies = Button(root,text='Gestion des Emploies',command=gestion_emploies)
        btn_gest_emploies.grid(row=1,column=2,columnspan=2,padx=10,pady=5)

        t = Frame(root,width=400,height=200)
        t.grid(row=3,column=0,columnspan=4)

        gestion_livres()
        root.mainloop()