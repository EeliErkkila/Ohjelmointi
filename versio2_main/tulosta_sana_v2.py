import os

def main():
    # Määritellään tiedoston polku niin, että se toimii riippumatta siitä,
    # mistä kansiosta ohjelma ajetaan
    tiedosto = os.path.join(os.path.dirname(__file__), "sana.txt")

    # Avataan tiedosto ja luetaan sisältö
    with open(tiedosto, "r", encoding="utf-8") as f:
        sana = f.read().strip()

    # Tulostetaan sana konsoliin
    print(sana)

if __name__ == "__main__":
    main()