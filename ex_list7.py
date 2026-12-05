numere = [10, 20, 30, 40, 50]
print("Lista initala:" , numere)
numere.extend([60, 70])

del numere[3]
del numere[0]

print("Lista dupa stergere:", numere)
numere.remove(50)
print("Lista finala:", numere)