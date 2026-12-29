prix = float(input("prix au comteur : "))

heure = float(input("Heure : "))


if prix < 0 or heure < 0 or heure > 23:
    print("err : prix or heure not valide")

elif heure >= 20 or heure < 6:
    total = prix * 1.5

    print(f'a payer : {total: .2f} DH')  # f_string
else:
    print(f'a payer : {prix: .2f} DH')  #
