
try:
    age=int(input("entrer votre age :"))
    if age>0 and age<=12:
        print("vouse etes un enfant")
    elif age>12 and age<=17:
        print("vous etes adolescent")
    elif age >=18 and age<=64:
        print("vous etes adulte")
    else:
        print("vous etes senior")
except ValueError:
    print("veuillez entrer un age valide")