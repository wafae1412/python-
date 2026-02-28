password="python123"
user_input=input("Entrer le mot de passe :")

while user_input!=password:
    print("mot de passe incorrecte veuillez ressayer:")
    user_input=input("Entrer le mot de passe ici :")

print("mot de passe correct, bienvenue !")