class Livre():
    def __init__(self,titre,auteur,annee,isbn): 
        self.__titre = titre
        self.__auteur = auteur
        self.__annee = annee
        self.__isbn = isbn

    def prepare_data(self):
        return [self.__titre , self.__auteur , self.__annee , self.__isbn]
