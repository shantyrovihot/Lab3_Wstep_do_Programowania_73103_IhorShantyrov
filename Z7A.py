#z7A
n = int(input("Podaj liczbę studentów: "))
suma = 0
i = 0

while i < n:
    punkty = float(input(f"Podaj punkty dla studenta {i + 1}: "))
    if punkty < 0 or punkty > 100:
        print("Nieprawidłowa liczba punktów! Pomijam...")
        continue
    suma += punkty
    i += 1

print(f"Średnia liczba punktów: {suma / n:.2f}")