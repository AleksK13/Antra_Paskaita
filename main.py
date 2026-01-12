import random
import re

print("---------------------------------------- 1 UZD ----------------------------------------")

vardas = "Bruce"
pavarde = "Willis"

if len(vardas)>len(pavarde):
    print(pavarde)
else: print(vardas)

print("---------------------------------------- 2 UZD ----------------------------------------")

vardas = "Bruce"
pavarde = "Willis"

print(vardas.upper() + " "+ pavarde.lower())

print("---------------------------------------- 3 UZD ----------------------------------------")

vardas = "Bruce"
pavarde = "Willis"
inicialai = (vardas[0]+(pavarde[0]))

print(inicialai)

print("---------------------------------------- 4 UZD ----------------------------------------")

vardas = "Bruce"
pavarde = "Willis"
galunes = (vardas[2:5]+ pavarde[3:6])
# galunes= (vardas[-3:]+ pavarde[-3:])
print(galunes)

print("---------------------------------------- 5 UZD ----------------------------------------")

kazkas = "An American in Paris"
x=kazkas.replace("a","*").replace("A","*")
# x=re.sub("[aeiouyAEIUOY]","*",kazkas)

print(x)

print("---------------------------------------- 6 UZD ----------------------------------------")

kazkas = "An American in Paris"
# vowels = "AaEeYyUuIiOo"

print(re.sub("[AaEeYyUuIiOo]","",kazkas))

print("---------------------------------------- 7 UZD ----------------------------------------")

starWars = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"
print(starWars)
# episode="".join(char for char in starWars if char.isdigit()) #traukia visus skaicius
episode = "".join(re.findall(r'\d',starWars)) #traukia visus skaicius
print(episode)

print("---------------------------------------- 7.1 UZD -------------Teisingai---------------")

tarWars = "Star Wars: Episode " + (" " * random.randint(1, 9)) + str(random.randint(1, 7)) + " - A New Hope"

# print(starWars[-14]) #grazina tik viena chara
#
# print(re.sub(r"[^\d]","",starWars)) #traukia visus skaicius
#
# print(re.sub(r"[^0-9]","",starWars)) #traukia visus skaicius

print(re.sub(r"[^0-9]","",starWars.split("Episode")[1])) #teisingiausia
print("---------------------------------------- 8 UZD ----------------------------------------")

zodis="paveikslas"
x = zodis[0]
y = zodis[-1]
if x.lower()==y.lower():
    print("Sutampa ")
else: print("Nesutampa")

print("---------------------------------------- 9 UZD ----------------------------------------")

zodis="paveikslas"
pirma = zodis[0]
paskutine = zodis[-1]
simboliu_kiekis =len(zodis)
pakeitimas=''
if len(zodis)>2:
    pakeitimas +="_"*(simboliu_kiekis-2)
print(pirma+pakeitimas+paskutine)
print("---------------------------------------- 10 UZD --------neatitinka salygos---------------")

text = "Man 24 metai"
# skaiciai = int("".join(re.findall(r'\d',text)))
# print(skaiciai)
skaiciai =0

if  len("".join(re.findall(r'\d',text)))>0:
    skaiciai=int("".join(re.findall(r'\d',text)))
    print("Yra skaiciu")

else: print("Nera skaiciu")

print("---------------------------------------- 10.1 UZD -------neatitinka salygos---------------")

text = "Man 24 metai"

# skaiciai = any(char.isdigit()for char in text)
# print(skaiciai)
if any(char.isdigit()for char in text):
    print("Yra skaiciu")
else: print("Nera skaiciu")


print("---------------------------------------- 11 UZD ----------------------------------------")#nebaigta

text = "Don't Be a Menace to South Central While Drinking Your Juice in the Hood"
text_lt="Tik nereikia gąsdinti Pietų Centro, geriant sultis pas save kvartale"
zodziu_skaicius = text.count(" ")+1
zodziu_skaicius2 = text_lt.count(" ")+1

# print(strip((text.split(" "))))#strip ar split?
print(f'zodziu skaicius yra {zodziu_skaicius}')
print(f'zodziu skaicius yra {zodziu_skaicius2}')