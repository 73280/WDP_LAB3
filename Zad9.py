text = input("Podaj tekst: ")
odwrocone = ""
for i in range(len(text)):
    odwrocone += text[i].swapcase()
print(odwrocone)