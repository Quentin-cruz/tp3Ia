def moyenne(liste):
    if len(liste) == 0:
        return 0
    return sum(liste) / len(liste)

print(moyenne([1, 2, 3, 4, 5]))
print(moyenne([10, 20, 30]))
print(moyenne([]))