def square(nm: int | float):
    if type(nm) is int or type(nm) is float:
        return nm**2
    print("Le paramètre doit être un nombre !")


print(square(2.5))
print(square(11))
print(square("a"))
