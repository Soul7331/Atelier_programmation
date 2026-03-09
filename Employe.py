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