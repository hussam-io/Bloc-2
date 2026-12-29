note = float(input("Note sur 20 : "))

if note < 0 or note > 20:
    print("not invalide!")

elif note >= 16:
    print("Très bien")
elif note >= 14:
    print("bien")
elif note >= 12:
    print("Assez bien")
elif note >= 10:
    print("Passable")
else:
    print("Note invalide")
