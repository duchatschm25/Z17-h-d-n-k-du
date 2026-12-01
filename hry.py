import random

max_pocet_pokusu = 10
delka_hadaneho_kodu = 5
hadane_slovo = []
hracovo_slovo = []


#----------priprava hadaneho slova----------

for i in range(delka_hadaneho_kodu):
    znak = random.randint(0, 15)
    hadane_slovo.append(znak)
    
print(hadane_slovo)

#----------priprava hracova slova----------

for i in range(delka_hadaneho_kodu):
    hracovo_slovo.append("-")
    
print(hracovo_slovo)


 