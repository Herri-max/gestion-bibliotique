from livre import Livre
from tkinter import *
import csv
from tkinter import messagebox
from tkinter import ttk


class Livre_interface:
    def __init__(self,root):

        self.interface = root
        self.titre = titre_input = Entry(self.interface)
        self.auteur = auteur_input = Entry(self.interface)
        self.annee = annee_input = Entry(self.interface)
        self.isbn = isbn_input = Entry(self.interface)
        self.text_area =text_area = Text(self.interface,width=45,height=15,font=('Arial',8))
        self.search_box =search_box= Entry(self.interface)
        self.search_by_comb = search_by_comb = ttk.Combobox(self.interface,values=['search by...',"Titre", "Auteur", "Annee", "ISBN"],state="readonly",width=10)


        # labels
        titre_Label = Label(self.interface,text='Titre')
        titre_Label.grid(row=0,column=0,padx=10,pady=10,columnspan=2)
        auteur_Label = Label(self.interface,text='Auteur')
        auteur_Label.grid(row=1,column=0,padx=10,pady=7,columnspan=2)
        annee_Label = Label(self.interface,text='Année')
        annee_Label.grid(row=2,column=0,padx=10,pady=7,columnspan=2)
        isbn_Label = Label(self.interface,text='ISBN')
        isbn_Label.grid(row=3,column=0,padx=10,pady=7,columnspan=2)

        # grid Entry
        titre_input.grid(row=0,column=2,pady=10,columnspan=2)
        auteur_input.grid(row=1,column=2,pady=7,columnspan=2)
        annee_input.grid(row=2,column=2,pady=7,columnspan=2)
        isbn_input.grid(row=3,column=2,pady=7,columnspan=2)

        # add button 
        add_btn = Button(self.interface,text='Ajoute',command=self.add)
        add_btn.grid(row=4,column=0,columnspan=2)

        # reset button
        effacer_btn = Button(self.interface,text='Effacer',command=self.effacer)
        effacer_btn.grid(row=4,column=2,columnspan=2)

        # show all button
        effacer_btn = Button(self.interface,text='Show all',command=self.show_all,width=30)
        effacer_btn.grid(row=5,column=0,columnspan=4,pady=8)

        # search
        search_box.grid(row=6,column=0,padx=5,pady=8)
        search_by_comb.grid(row=6,column=2,pady=8)
        search_by_comb.current(0)
        # search btn
        btn_search= Button(self.interface,text='search',font=('',7),width=7,command=self.search)
        btn_search.grid(row=6,column=3,pady=8)
        
        # text Area
        text_area.grid(row=8,column=0,columnspan=4,pady=15,padx=5)
        text_area['state']='disabled'



    def effacer(self):
        self.isbn.delete(0,END)
        self.annee.delete(0,END)
        self.auteur.delete(0,END)
        self.titre.delete(0,END)
            
    def add(self):
        titre = self.titre.get().strip()
        auteur = self.auteur.get().strip()
        annee = self.annee.get().strip()
        isbn = self.isbn.get().strip()
        if titre != "" and auteur!="" and annee!="" and isbn != '':
            livre_obj = Livre(titre,auteur,annee,isbn)
            donne_livre = livre_obj.prepare_data()
            with open('livres.csv','a',newline="") as f :
                ecrivain = csv.writer(f)
                ecrivain.writerow(donne_livre)
            self.effacer()
        else:
            ansr = messagebox.askyesno('Vide inputs','One of the inputs are empty.Did you want to save it? ')
            if ansr :
                livre_obj = Livre(titre,auteur,annee,isbn)
                donne_livre = livre_obj.prepare_data()
                with open('livres.csv','a',newline="") as f :
                    ecrivain = csv.writer(f)
                    ecrivain.writerow(donne_livre)
                self.effacer()

    def show_all(self):
        self.text_area['state']=NORMAL
        all_data = ''
        with open('livres.csv','r') as f:
            lecteur = csv.reader(f)
            for livre in list(lecteur)[1:]:
                all_data+=str(livre)+"\n"
        self.text_area.delete(0.0,END)
        self.text_area.insert(END,all_data)
        self.text_area['state']='disabled'   
    

    def search(self):
        self.text_area['state']=NORMAL
        value_search = self.search_box.get()
        by = self.search_by_comb.get()
        if by != 'search by...':
            trouver = False
            with open('livres.csv') as f:
                lecteur = csv.DictReader(f)
                for livre in lecteur:
                    if livre[by] == value_search:
                        self.text_area.delete(0.0,END)
                        self.text_area.insert(0.0,livre)
                        trouver = True
                        break
                if not trouver:
                    self.text_area.delete(0.0,END)
                    self.text_area.insert(0.0,'no such livre match')
                else:
                    global btn_remove
                    btn_remove= Button(self.interface,text='Suppremer',font=('',7),pady=6,command=lambda:self.suppremer_livre(livre))
                    btn_remove.grid(row=7,column=0,columnspan=2)

                    global btn_edit
                    btn_edit= Button(self.interface,text='Update',font=('',7),pady=6,command=lambda :self.update_livre(livre))
                    btn_edit.grid(row=7,column=2,columnspan=2)
        else:
            messagebox.showwarning('Invalide search','Please chose catygory to search!')
        self.text_area['state']='disabled'

    def suppremer_livre(self,livre):
        self.text_area['state']=NORMAL
        with open("livres.csv") as f:
            lecteur = csv.DictReader(f)
            livres = list(lecteur)
            livres.remove(livre)
        with open('livres.csv',"w",newline="") as f:
            ecrivain = csv.DictWriter(f,fieldnames=livre.keys())
            ecrivain.writeheader()
            ecrivain.writerows(livres)
        self.text_area.delete(0.0,END)
        self.text_area.insert(0.0,'Livre suppremre !')
        self.search_box.delete(0,END)
        btn_remove['state']=DISABLED
        btn_edit['state']=DISABLED
        self.search_by_comb.current(0)
        self.text_area['state']='disabled'

    def update_livre(self,livre):
        update_window = Tk()
        update_window.title('Update livre')
        update_window.geometry("210x189")

        def save():
            new_titre = titre_input.get()
            new_auteur = auteur_input.get()
            new_annee = annee_input.get()
            new_isbn = isbn_input.get()
            with open('livres.csv') as f:
                lecteur = csv.DictReader(f)
                livres = list(lecteur)
                for book in livres:
                    if book == livre:
                        book['Titre']=new_titre
                        book['Auteur']=new_auteur
                        book['Annee']=new_annee
                        book['ISBN']=new_isbn
                        self.text_area.delete(0.0,END)
                        self.text_area.insert(0.0,book)
                        break
            with open('livres.csv','w',newline='') as f:
                ecrivain = csv.DictWriter(f,fieldnames=livre.keys())
                ecrivain.writeheader()
                ecrivain.writerows(livres)
            btn_edit.grid_forget()
            btn_remove.grid_forget()
            update_window.destroy()
            self.search_box.delete(0,END)
            self.search_by_comb.current(0)
            self.show_all()
            messagebox.showinfo('Update','The book has been updated!!')
            
            
                
        titre_Label = Label(update_window,text='Titre')
        titre_Label.grid(row=0,column=0,padx=10,pady=10,columnspan=2)
        titre_input = Entry(update_window)
        titre_input.grid(row=0,column=2,pady=10,columnspan=2)
        titre_input.insert(0,livre['Titre'])

        auteur_Label = Label(update_window,text='Auteur')
        auteur_Label.grid(row=1,column=0,padx=10,pady=7,columnspan=2)
        auteur_input = Entry(update_window)
        auteur_input.grid(row=1,column=2,pady=7,columnspan=2)
        auteur_input.insert(0,livre['Auteur'])


        annee_Label = Label(update_window,text='Année')
        annee_Label.grid(row=2,column=0,padx=10,pady=7,columnspan=2)
        annee_input = Entry(update_window)
        annee_input.grid(row=2,column=2,pady=7,columnspan=2)
        annee_input.insert(0,livre['Annee'])


        isbn_Label = Label(update_window,text='ISBN')
        isbn_Label.grid(row=3,column=0,padx=10,pady=7,columnspan=2)
        isbn_input = Entry(update_window)
        isbn_input.grid(row=3,column=2,pady=7,columnspan=2)
        isbn_input.insert(0,livre['ISBN'])

        save_btn=Button(update_window,text="save",width=10,command=save)
        save_btn.grid(row=4,column=0,columnspan=4,pady=12)



        update_window.mainloop()