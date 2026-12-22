from employe import Employe
from tkinter import *
import csv
from tkinter import messagebox
from tkinter import ttk



class Employe_interface:
    def __init__(self,root):

        self.interface = root
        self.nom = nom_input = Entry(self.interface)
        self.prenom = prenom_input = Entry(self.interface)
        self.date_naiss = dateNai_input = Entry(self.interface)
        self.salair = salair_input = Entry(self.interface)
        self.heur_travail = date_travail = ttk.Combobox(self.interface,values=["7:30am | 11:30am","11:30am | 3:30pm","3:30pm| 7:30pm"],state="readonly",width=10)
        self.text_area =text_area = Text(self.interface,width=45,height=15,font=('Arial',8))
        self.search_box =search_box= Entry(self.interface)
        self.search_by_comb = search_by_comb = ttk.Combobox(self.interface,values=['search by...',"Nom", "Date Naissance", "Salair", "Heur Travail"],state="readonly",width=10)


        # labels
        nom_Label = Label(self.interface,text='Nom')
        nom_Label.grid(row=0,column=0,padx=10,pady=10,columnspan=2,sticky=W)
        prenom_Label = Label(self.interface,text='Prenom')
        prenom_Label.grid(row=1,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        date_nai_Label = Label(self.interface,text='Date de Naissance')
        date_nai_Label.grid(row=2,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        salair_Label = Label(self.interface,text='Salair')
        salair_Label.grid(row=3,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        heur_travail_Label = Label(self.interface,text='Heur de travail')
        heur_travail_Label.grid(row=4,column=0,padx=10,pady=7,columnspan=2,sticky=W)

        # grid Entry
        nom_input.grid(row=0,column=2,pady=10,columnspan=2,sticky=W)
        prenom_input.grid(row=1,column=2,pady=7,columnspan=2,sticky=W)
        dateNai_input.grid(row=2,column=2,pady=7,columnspan=2,sticky=W)
        salair_input.grid(row=3,column=2,pady=7,columnspan=2,sticky=W)
        date_travail.grid(row=4,column=2,pady=7,columnspan=2,sticky=W)
        date_travail.current(0)

        # add button 
        add_btn = Button(self.interface,text='Ajoute',command=self.add)
        add_btn.grid(row=5,column=0,columnspan=2)

        # reset button
        effacer_btn = Button(self.interface,text='Effacer',command=self.effacer)
        effacer_btn.grid(row=5,column=2,columnspan=2)

        # show all button
        effacer_btn = Button(self.interface,text='Show all',command=self.show_all,width=30)
        effacer_btn.grid(row=6,column=0,columnspan=4,pady=8)

        # search
        search_box.grid(row=7,column=0,padx=5,pady=8)
        search_by_comb.grid(row=7,column=2,pady=8)
        search_by_comb.current(0)
        # search btn
        btn_search= Button(self.interface,text='search',font=('',7),width=7,command=self.search)
        btn_search.grid(row=7,column=3,pady=8)
        
        # text Area
        text_area.grid(row=9,column=0,columnspan=4,pady=15,padx=5)
        text_area['state']='disabled'



    def effacer(self):
        self.nom.delete(0,END)
        self.prenom.delete(0,END)
        self.date_naiss.delete(0,END)
        self.salair.delete(0,END)
        self.heur_travail.current(0)

    def add(self):
        nom = self.nom.get().strip()
        prenom = self.prenom.get().strip()
        date_naiss = self.date_naiss.get().strip()
        salair = self.salair.get().strip()
        heur_tra = self.heur_travail.get().strip()
        if nom != "" and prenom!="" and date_naiss!="" and salair != '' and heur_tra!='':
            employe = Employe(nom,prenom,date_naiss,salair,heur_tra)
            donne_employe = employe.prepare_data()
            with open('emploies.csv','a',newline="") as f :
                ecrivain = csv.writer(f)
                ecrivain.writerow(donne_employe)
            self.effacer()
        else:
            ansr = messagebox.askyesno('Vide inputs','One of the inputs are empty.Did you want to save it? ')
            if ansr :
                employe = Employe(nom,prenom,date_naiss,salair,heur_tra)
                donne_employe = employe.prepare_data()
                with open('emploies.csv','a',newline="") as f :
                    ecrivain = csv.writer(f)
                    ecrivain.writerow(donne_employe)
                self.effacer()

    def show_all(self):
        self.text_area['state']=NORMAL
        all_data = ''
        with open('emploies.csv','r') as f:
            lecteur = csv.reader(f)
            for employe in list(lecteur)[1:]:
                all_data+=str(employe)+"\n"
        self.text_area.delete(0.0,END)
        self.text_area.insert(END,all_data)
        self.text_area['state']='disabled'   
    

    def search(self):
        self.text_area['state']=NORMAL
        value_search = self.search_box.get()
        by = self.search_by_comb.get()
        if by != 'search by...':
            trouver = False
            with open('emploies.csv') as f:
                lecteur = csv.DictReader(f)
                for employe in lecteur:
                    if employe[by] == value_search:
                        self.text_area.delete(0.0,END)
                        self.text_area.insert(0.0,employe)
                        trouver = True
                        break
                if not trouver:
                    self.text_area.delete(0.0,END)
                    self.text_area.insert(0.0,'no such Employe match')
                else:
                    global btn_remove
                    btn_remove= Button(self.interface,text='Suppremer',font=('',7),pady=6,command=lambda:self.suppremer_employe(employe))
                    btn_remove.grid(row=8,column=0,columnspan=2)

                    global btn_edit
                    btn_edit= Button(self.interface,text='Update',font=('',7),pady=6,command=lambda :self.update_employe(employe))
                    btn_edit.grid(row=8,column=2,columnspan=2)
        else:
            messagebox.showwarning('Invalide search','Please chose catygory to search!')
        self.text_area['state']='disabled'

    def suppremer_employe(self,employe):
        self.text_area['state']=NORMAL
        with open("emploies.csv") as f:
            lecteur = csv.DictReader(f)
            emploies = list(lecteur)
            emploies.remove(employe)
        with open('emploies.csv',"w",newline="") as f:
            ecrivain = csv.DictWriter(f,fieldnames=employe.keys())
            ecrivain.writeheader()
            ecrivain.writerows(emploies)
        self.text_area.delete(0.0,END)
        self.search_box.delete(0,END)
        self.text_area.insert(0.0,'Employe suppremre !')
        btn_remove['state']=DISABLED
        btn_edit['state']=DISABLED
        self.search_by_comb.current(0)
        self.text_area['state']='disabled'

    def update_employe(self,employe):
        update_window = Tk()
        update_window.title('Update Employe')
        update_window.geometry("240x230")

        def save():
            new_nom = nom_input.get()
            new_prenom = prenom_input.get()
            new_dateNai = dateNai_input.get()
            new_salair = salair_input.get()
            new_heur_travail = heurTra_input.get()
            with open('emploies.csv') as f:
                lecteur = csv.DictReader(f)
                emploies = list(lecteur)
                for emp in emploies:
                    if emp == employe:
                        emp['Nom']=new_nom
                        emp['Prenom']=new_prenom
                        emp['Date Naissance']=new_dateNai
                        emp['Salair']=new_salair
                        emp['Heur Travail']=new_heur_travail
                        break
            with open('emploies.csv','w',newline='') as f:
                ecrivain = csv.DictWriter(f,fieldnames=employe.keys())
                ecrivain.writeheader()
                ecrivain.writerows(emploies)
            btn_edit.grid_forget()
            btn_remove.grid_forget()
            update_window.destroy()
            self.search_box.delete(0,END)
            self.search_by_comb.current(0)
            self.show_all()
            messagebox.showinfo('Update','The Employe has been updated!!')
            
            
                
        nom_Label = Label(update_window,text='Nom')
        nom_Label.grid(row=0,column=0,padx=10,pady=10,columnspan=2,sticky=W)
        nom_input = Entry(update_window)
        nom_input.grid(row=0,column=2,pady=10,columnspan=2)
        nom_input.insert(0,employe['Nom'])

        prenom_label = Label(update_window,text='Prenom')
        prenom_label.grid(row=1,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        prenom_input = Entry(update_window)
        prenom_input.grid(row=1,column=2,pady=7,columnspan=2)
        prenom_input.insert(0,employe['Prenom'])


        dateNai_Label = Label(update_window,text='Date Naissance')
        dateNai_Label.grid(row=2,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        dateNai_input = Entry(update_window)
        dateNai_input.grid(row=2,column=2,pady=7,columnspan=2)
        dateNai_input.insert(0,employe['Date Naissance'])


        salair_Label = Label(update_window,text='Salair')
        salair_Label.grid(row=3,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        salair_input = Entry(update_window)
        salair_input.grid(row=3,column=2,pady=7,columnspan=2)
        salair_input.insert(0,employe['Salair'])

        heurTra_Label = Label(update_window,text='Heur Travail')
        heurTra_Label.grid(row=4,column=0,padx=10,pady=7,columnspan=2,sticky=W)
        heurTra_input= ttk.Combobox(update_window,values=["7:30am | 11:30am","11:30am | 3:30pm","3:30pm| 7:30pm"],state="readonly",width=10)
        heurTra_input.grid(row=4,column=2,pady=7,columnspan=2)
        index = 0
        for value in ["7:30am | 11:30am","11:30am | 3:30pm","3:30pm| 7:30pm"]:
            if value == employe['Heur Travail']:
                heurTra_input.current(index)
            index+=1

        save_btn=Button(update_window,text="save",width=10,command=save)
        save_btn.grid(row=5,column=0,columnspan=4,pady=12)



        update_window.mainloop()