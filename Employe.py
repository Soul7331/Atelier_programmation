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
            print("Voiture de service attribuée :")
            print("  Matricule :", self.voitureService.matricule)
            print("  Année :", self.voitureService.annee)
            print("  Marque :", self.voitureService.marque)
            print("  Kilométrage :", self.voitureService.kilometrage)
        else:
            print("Aucune voiture de service attribuée.")

        print()

    def affecterVoiture(self, voiture):
        if self.voitureService is not None:
            print(f"{self.prenom} {self.nom} possède déjà une voiture de service.")
            return
        if voiture.chauffeur is not None:
            print(f"La voiture {voiture.matricule} est déjà attribuée à {voiture.chauffeur.prenom} {voiture.chauffeur.nom}.")
            return
        self.voitureService = voiture
        voiture.chauffeur = self

        print(f"La voiture {voiture.matricule} a été attribuée à {self.prenom} {self.nom}.")

    def retirerVoiture(self):
        if self.voitureService is None:
            print(f"{self.prenom} {self.nom} n'a aucune voiture à retirer.")
            return
        voiture = self.voitureService

        voiture.chauffeur = None
        self.voitureService = None

        print(f"La voiture {voiture.matricule} a été retirée de {self.prenom} {self.nom}.")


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
            print("  Numéro de permis :", self.chauffeur.numeroPermis)
            print("  Nom :", self.chauffeur.nom)
            print("  Prénom :", self.chauffeur.prenom)
        else:
            print("Aucun chauffeur associé.")

        print()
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

print()
print("===== AFFICHAGE APRÈS AFFECTATION =====")
e1.afficherInformations()
e2.afficherInformations()
e3.afficherInformations()

v1.afficherInformations()
v2.afficherInformations()
v3.afficherInformations()

print("===== RETRAIT D'UNE VOITURE =====")
e1.retirerVoiture()

print()
print("===== AFFICHAGE APRÈS RETRAIT =====")
e1.afficherInformations()
v1.afficherInformations()

print("===== TEST DES RÈGLES =====")
e3.affecterVoiture(v2)
e2.affecterVoiture(v3)