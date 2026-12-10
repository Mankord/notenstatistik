noten = [1, 2, 2, 1, 4, 3]

def durchschnitt(noten):
    return sum(noten) / len(noten)

def anzahl(noten):
    summe = 0
    for note in noten:
        summe += 1
    return summe

print("Durchschnitt:", durchschnitt(noten))
print("Anzahl:", anzahl(noten))