class Voiture:
    def __init__(self, matricule, annee, marque, kilometrage):
        self.matricule = matricule
        self.annee = annee
        self.marque = marque
        self.kilometrage = kilometrage
        self.chauffeur = None

    def afficherInformations(self):
        print("----- Informations de la voiture -----")
        print("Matricule :", self.matricule)
        print("Année :", self.annee)
        print("Marque :", self.marque)
        print("Kilométrage :", self.kilometrage)

        if self.chauffeur is not None:
            print("Chauffeur associé :")
            print("Nom :", self.chauffeur.nom)
            print("Prénom :", self.chauffeur.prenom)
        else:
            print("Aucun chauffeur associé")

        print()