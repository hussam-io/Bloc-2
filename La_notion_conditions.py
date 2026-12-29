age = 18

if age >= 18:
    print("majeur")
else:
    print("mineur")

# compare
print(5 == 5, 5 != 3)

print(18 >= 18, 18 > 18)

####elif

note = 13
if note >= 14:
    print("bien")
elif note >= 10:
    print("passable")
else:
    print("non admis")


# deux condition

note = 13
print(note >= 0 and note <= 20)

print(note < 0 or note > 20)


# tp_pair_or_impair
print(17 >= 18)
print(18 >= 18)
print(19 >= 18)

# n = int(input('nombre : '))
# if n % 2 == 0:
# print("pair")  # زوجي
# else:
# print("impair")


# tp_age 17 18 19
# age = int(input("age : "))
# if age >= 18:
# print("majeur")
# else:
# print("mineur")

# add note
note = float(input("add note : "))

if note < 10:
    print("Non admis")
elif note >= 10 and note <= 11.99:
    print("passable")
elif note >= 12 and note <= 13.99:
    print("assez bien")
elif note >= 14 and note <= 15.99:
    print("bien")
else:
    print("tree bien")
