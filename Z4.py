#z4
n = int(input("Podaj liczbę zamówionych potraw: "))
x = int(input("Podaj liczbę gości (wraz z Tobą): "))
suma = 0
i = 0

while i < n:
    cena = float(input(f"Podaj cenę potrawy {i+1}: "))
    suma += cena
    i += 1

srednia = suma / n
każ_osobe = suma / x
print("Średnia cena potrawy:", round(srednia, 2), "zł")
print("Każdy gość zapłaci:", round(każ_osobe, 2), "zł")