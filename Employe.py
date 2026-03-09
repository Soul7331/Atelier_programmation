class Employe:
    def __init__(self, numeroPermis, nom, prenom):
        self.numeroPermis = numeroPermis
        self.nom = nom
        self.prenom = prenom
        self.voitureService = None
    def afficherInformations(self):
            print("----- Informations de l'employé -----")
            print("Numéro de permis :", self.numeroPermis)
            print("Nom :", self.nom)
            print("Prénom :", self.prenom)

        if self.voitureService is not None:
            print("Voiture de service attribuée")
        else:
            print("Aucune voiture de service attribuée")

            print()
    def affecterVoiture(self, voiture):
        if self.voitureService is not None:
            print(f"{self.prenom} {self.nom} possède déjà une voiture.")
            return

        if voiture.chauffeur is not None:
            print(f"La voiture {voiture.matricule} est déjà attribuée.")
            return

    self.voitureService = voiture
    voiture.chauffeur = self

    print(f"La voiture {voiture.matricule} est attribuée à {self.prenom} {self.nom}.")

def retirerVoiture(self):
     if self.voitureService is None:
            print(f"{self.prenom} {self.nom} n'a aucune voiture à retirer.")
            return

        voiture = self.voitureService
        voiture.chauffeur = None
        self.voitureService = None

    print(f"La voiture {voiture.matricule} a été retirée de {self.prenom} {self.nom}.")
def retirerVoiture(self):
    if self.voitureService is None:
        print(f"{self.prenom} {self.nom} n'a aucune voiture à retirer.")
        return

    voiture = self.voitureService
    voiture.chauffeur = None
    self.voitureService = None

    print(f"La voiture {voiture.matricule} a été retirée de {self.prenom} {self.nom}.")
from voiture import Voiture


e1 = Employe("PER12345", "Diallo", "Moussa")
e2 = Employe("PER67890", "Traore", "Aminata")
e3 = Employe("PER24680", "Kone", "Souleymane")

v1 = Voiture("AA-111", 2020, "Toyota", 45000)
v2 = Voiture("BB-222", 2022, "Honda", 18000)
v3 = Voiture("CC-333", 2019, "Ford", 72000)

print("===== AFFICHAGE INITIAL =====")

e1.afficherInformations()
e2.afficherInformations()
e3.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
v3.afficherInformations()

print("===== AFFECTATION DES VOITURES =====")

e1.affecterVoiture(v1)
e2.affecterVoiture(v2)

print("\n===== AFFICHAGE APRÈS AFFECTATION =====")

e1.afficherInformations()
e2.afficherInformations()
e3.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
v3.afficherInformations()

print("\n===== RETRAIT D'UNE VOITURE =====")

e1.retirerVoiture()

print("\n===== AFFICHAGE APRÈS RETRAIT =====")

e1.afficherInformations()
v1.afficherInformations()

print("\n===== TEST DES RÈGLES =====")

e3.affecterVoiture(v2)
e2.affecterVoiture(v3)