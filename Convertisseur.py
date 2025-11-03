print(" Convertisseur de devises")
print("1 = EURO, 2 = USD, 3 = CAD")

while True:
    # Vérification du montant
    while True:
        try:
            n = float(input("Entrez le montant à convertir : "))
            if n < 0:
                print("Erreur : le montant doit être positif.")
            else:
                break
        except ValueError:
            print("Erreur : entrez un nombre valide.")

    # Vérification de la devise source
    while True:
        m = input("Quelle est la devise initiale ? (1=EURO, 2=USD, 3=CAD) : ")
        if m in ["1", "2", "3"]:
            break
        else:
            print("Erreur : choisissez 1, 2 ou 3.")

    # Vérification de la devise cible
    while True:
        p = input("Quelle devise voulez-vous ? (1=EURO, 2=USD, 3=CAD) : ")
        if p in ["1", "2", "3"]:
            break
        else:
            print("Erreur : choisissez 1, 2 ou 3.")

    # Conversion
    def convertisseur_devises(n, m, p):
        if m == "1" and p == "2":
            return n / 1.5
        elif m == "2" and p == "1":
            return n * 1.5
        elif m == "1" and p == "3":
            return n * 2
        elif m == "3" and p == "1":
            return n / 2
        elif m == "2" and p == "3":
            return n * 3
        elif m == "3" and p == "2":
            return n / 3
        else:
            return n  # même devise

    resultat = convertisseur_devises(n, m, p)
    print(f"Le montant converti est de : {resultat:.2f}")

    # Option pour continuer ou quitter
    continuer = input("Voulez-vous faire une autre conversion ? (oui/non) : ").lower()
    if continuer != "oui":
        print("Merci d'avoir utilisé le convertisseur !")
        break
