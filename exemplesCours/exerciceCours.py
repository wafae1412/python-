# exercice variable et type 
nom = "Ahmed"
age = 20
note = 14.5
est_valide = True

print(nom)
print(type(age))



# casting + input


age_user = int(input("Donner votre age : "))
print(f"Votre age est {age_user}")


# operateurs arithmetiques

a = 10
b = 3

print(a + b)
print(a - b)
print(a * b)
print(a / b)
print(a // b)
print(a % b)
print(a ** b)


# CONDITIONS IF


temperature = 25

if temperature > 20:
    print("Il fait chaud")


# IF / ELSE


age = int(input("Age : "))

if age >= 18:
    print("Accès autorisé")
else:
    print("Accès refusé")



# IF / ELIF / ELSE


note = 14

if note >= 16:
    print("Très bien")
elif note >= 12:
    print("Bien")
else:
    print("Insuffisant")



# OPERATEURS LOGIQUES


age = 25
a_carte = True

if age >= 21 and a_carte:
    print("Autorisé")
else:
    print("Refusé")



# CHAINE VIDE


nom = input("Entrer votre nom : ")

if nom == "":
    print("Champ vide")
else:
    print("Bonjour", nom)



# BOUCLE WHILE


i = 0

while i < 5:
    print(i)
    i += 1



# VALIDATION AVEC WHILE


age = -1

while age < 0 or age > 120:
    age = int(input("Age (0-120) : "))

print("Age valide")



# BOUCLE FOR (range)


for i in range(5):
    print(i)



# PARCOURIR UNE LISTE


fruits = ["pomme", "banane", "orange"]

for fruit in fruits:
    print(fruit)



# PARCOURIR UNE CHAINE


mot = "Python"

for lettre in mot:
    print(lettre)



# COMPTEUR DE VOYELLES


phrase = "Bonjour Python"
voyelles = "aeiouyAEIOUY"
compteur = 0

for c in phrase:
    if c in voyelles:
        compteur += 1

print("Nombre de voyelles :", compteur)



# BREAK


for i in range(10):
    if i == 5:
        break
    print(i)


# CONTINUE


for i in range(5):
    if i == 2:
        continue
    print(i)