class Employe :
    def __init__(self,nom,prenom,dateNai,salair,heurTra):
        self.__nom = nom
        self.__prenom = prenom
        self.__date_naiss = dateNai
        self.__salair = salair
        self.__heur_travail = heurTra


    def prepare_data(self):
        return [self.__nom, self.__prenom , self.__date_naiss , self.__salair,self.__heur_travail]
