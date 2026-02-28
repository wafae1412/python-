
contacts = ["sarah", "ahmed", "bouchra", "wafae"]

while True:
    try:
      
        print("1. Ajouter un contact")
        print("2. Afficher les contacts")
        print("3. Quitter")

        choix = int(input("Votre choix : "))

        if choix == 1:
            nouveau_contact = input("Entrer le nom du contact : ")
            contacts.append(nouveau_contact)
            print("Contact ajouté avec succès.")
        elif choix == 2:
            print("Liste des contacts :")
            for index, nom in enumerate(contacts, start=1):
                print(index, nom)
        elif choix == 3:
            print("Au revoir !")
            break
        else:
            print("Choix invalide.")
    except ValueError:
        print("Veuillez entrer un nombre valide.")