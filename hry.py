import random
# pyinstaller --onefile muj_skript.py převod na exe

max_pocet_pokusu = 10
delka_hadaneho_kodu = 5
hadane_slovo = []
hracovo_slovo = []
bezi = True 
pocet_pokusu = 0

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
    #znak = prevod_na_hexadec(znak)
    hadane_slovo.append(znak)
    
#print(hadane_slovo) #testovací print pro debug odeberte na začátek řádku #

#----------priprava hracova slova----------

for i in range(delka_hadaneho_kodu):
    hracovo_slovo.append("-")
    

while bezi and pocet_pokusu <= max_pocet_pokusu:
    spravne_cislo_na_spravne_pozici = 0
    spravne_cislo_na_spatne_pozici = 0

    
    #Vstup od hráče
    print(hracovo_slovo)
    hrac_INPUT = input("Zadej cislo !!POZOR ČÍSLA JSOU DECIMÁLNÍ A ČÍSLA ODDĚL MEZEROU!!")
    hrac_INPUT_seznam = hrac_INPUT.split()
    #print(hrac_INPUT_seznam)
    

    for i, prvek in enumerate(hrac_INPUT_seznam):
        try:
            
            if int(hrac_INPUT_seznam[i]) == hadane_slovo[i]:
                spravne_cislo_na_spravne_pozici += 1
                
            if i in hadane_slovo:
                spravne_cislo_na_spatne_pozici += 1
                
        except:
            print(hrac_INPUT_seznam[i] + " má špatný datový typ")
            print("zkuste celé číslo")
    
            
    print("červená (správně)" + str(spravne_cislo_na_spravne_pozici))
    print("bílá (na jiné pozici)" + str(spravne_cislo_na_spatne_pozici))
    
    if spravne_cislo_na_spravne_pozici == len(hrac_INPUT_seznam):
        bezi = False
        
    pocet_pokusu += 1
        

if pocet_pokusu <= max_pocet_pokusu:
    print("došli pokusy")

