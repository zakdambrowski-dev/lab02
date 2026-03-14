# Lista ocen (uzupełniona zgodnie z przykładem)
oceny = [4, 5, 3, 4, 5, 2, 4, 3]

# Obliczenia
n = len(oceny)
srednia = sum(oceny) / n
posortowane = sorted(oceny)

# Mediana
if n % 2 == 1:
    mediana = posortowane[n // 2]
else:
    mediana = (posortowane[n // 2 - 1] + posortowane[n // 2]) / 2

# Słownik wyników
wyniki = {
    "srednia": round(srednia, 2),
    "mediana": mediana,
    "min": min(oceny),
    "max": max(oceny),
    "ile_powyzej_sredniej": len([o for o in oceny if o > srednia])
}

print(f"Wyniki analizy: {wyniki}")
