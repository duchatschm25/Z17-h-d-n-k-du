import random

max_pocet_pokusu = 10
delka_hadaneho_kodu = 5
hadane_slovo = []
hracovo_slovo = []


def prevod_na_hexadec(cislo):
    if cislo == 10:
        return "A"
    
    elif cislo == 11:
        return "B"
    
    elif cislo == 12:
        return "C"
    
    elif cislo == 13:
        return "D"
    
    elif cislo == 14:
        return "E"
    
    elif cislo == 15:
        return "F"
    
    else:
        return cislo


#----------priprava hadaneho slova----------

for i in range(delka_hadaneho_kodu):
    znak = random.randint(0, 15)
    znak = prevod_na_hexadec(znak)
    hadane_slovo.append(znak)
    
print(hadane_slovo)

#----------priprava hracova slova----------

for i in range(delka_hadaneho_kodu):
    hracovo_slovo.append("-")
    
print(hracovo_slovo)

while hracovo_slovo != hadane_slovo:
    hrac_INPUT = input("Zadej cislo !!POZOR ČÍSLA JSOU HEXADECIMÁLNÍ A ČÍSLA ODDĚL MEZEROU!!")
    hrac_INPUT_seznam = hrac_INPUT.split()
    print(hrac_INPUT_seznam)




