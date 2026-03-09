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