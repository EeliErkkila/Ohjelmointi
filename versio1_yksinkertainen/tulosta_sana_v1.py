# Yksinkertainen esimerkki Python-ohjelmasta,
# joka lukee tiedoston ja tulostaa sen sisältämän sanan.

import os

# Määritellään tiedoston polku automaattisesti samaan kansioon kuin tämä tiedosto
tiedosto = os.path.join(os.path.dirname(__file__), "sana.txt")

# Avataan tiedosto ja luetaan sisältö
with open(tiedosto, "r", encoding="utf-8") as f:
    sana = f.read().strip()

# Tulostetaan sana konsoliin
print(sana)
