#z9
imie = input("Podaj swoje imię: ")
nazwisko = input("Podaj nazwisko: ")
print("Witaj", imie)
inicjaly = imie[0].upper() + nazwisko[0].upper()
print("Inicjały:", inicjaly)

wiek = input("Podaj swój wiek: ")
print("Twój wiek to:", wiek)

tekst = input("Podaj łańcuch tekstowy: ")
print(tekst * 5)
tekst1 = input("Podaj pierwszy łańcuch: ")
tekst2 = input("Podaj drugi łańcuch: ")
tekst3 = tekst1 + tekst2
print(tekst3)

tekst4 = input("Podaj pierwszy łańcuch: ")
tekst5 = input("Podaj drugi łańcuch: ")
polaczone = tekst4 + tekst5
polowa = len(polaczone) // 2
tekst6 = polaczone[:polowa]
print(tekst6)