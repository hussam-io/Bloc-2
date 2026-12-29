# -----------     -1------0-------1

a = float(input("add a : "))
b = float(input("add b : "))
c = float(input("add c : "))


if a == 0 or b == 0 or c == 0:
    print("err!")


# ___________________________
# 1) + + +
# 2) - - +
# 3) - + -
# 4) + - -
# ___________________________
elif (
    (a > 0 and b > 0 and c > 0)
    or (a < 0 and b < 0 and c > 0)
    or (a < 0 and b > 0 and c < 0)
    or (a > 0 and b < 0 and c < 0)
):
    print("positif")
else:
    print("negativ")
