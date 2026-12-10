noten = [1, 2, 2, 1, 4, 3]

def durchschnitt(noten):
    return sum(noten) / len(noten)

def anzahl(noten):
    return len(noten) + 1

print("Durchschnitt:", durchschnitt(noten))
print("Anzahl:", anzahl(noten))