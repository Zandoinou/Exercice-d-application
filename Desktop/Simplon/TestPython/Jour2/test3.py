note=float(input("Entrer votre note : "))
if note < 10 :
    print("Echec")
elif note < 12:
    print("Passable")
elif note < 16 :
    print("Bien")
else :
    print("Excellent")