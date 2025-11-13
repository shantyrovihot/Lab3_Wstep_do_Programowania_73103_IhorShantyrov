#z7B
suma = 0
licznik = 0

while True:
    punkty = input("Podaj punkty studenta (lub wpisz 'stop' aby zakończyć): ")

    if punkty.lower() == "stop":
        break

    punkty = float(punkty)

    if punkty < 0 or punkty > 100:
        print("Nieprawidłowa liczba punktów! Pomijam...")
        continue

    suma += punkty
    licznik += 1

if licznik > 0:
    print(f"Średnia liczba punktów: {suma / licznik:.2f}")
else:
    print("Nie wprowadzono żadnych danych.")