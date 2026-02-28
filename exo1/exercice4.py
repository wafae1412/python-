nombre1=int(input("entrer le premier nombre :"))
nombre2=int(input("entrer le deuxieme nombre :"))
print("veuillerz choisir unr operation : \n ")
print("1. addition")
print("2 . soustraction")
print("3. multiplication")
print("4. division")
operation=int(input("votre choix:"))
match operation:
        case 1:
            print(nombre1+nombre2)
        case 2:
            print(nombre1-nombre2)
        case 3:
            print(nombre1*nombre2)
        case 4:
            if nombre2!=0:
                print(nombre1/nombre2)
            else:
                print("impossible de diviser par 0")    

                    

   
