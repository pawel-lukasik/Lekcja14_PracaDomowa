import requests
import os
import json

def przywitanie():
    print(80 * "-")
    tekst = """
    Prosta aplikacja do sprawdzenia pogody w mieście Warszawa. 
    Po podaniu daty otrzymasz odpowiedź czy w danym dniu będzie padało.
    Dane pogodowe pochodzą z serwisu open-meteo.com
    """
    print(tekst)
    print(80 * "-")

def pobierz_dane_z_api(data):
    print("Pobieram dane z API...")
    url = f"https://api.open-meteo.com/v1/forecast?latitude=52.242726&longitude=21.014971&hourly=rain&daily=rain_sum&timezone=Europe%2FLondon&start_date={data}&end_date={data}"
    odpowiedz = requests.get(url)
    if odpowiedz.status_code == 200:
        print("Odpowiedź z API prawidłowa :)")
        dane = odpowiedz.json()
        return dane["hourly"]["rain"]
    else:
        print("Odpowiedź z API nieprawidłowa :( sprawdź czy poprawnie wpisałeś datę!")
        return False

def czy_pada(opady):
    suma_opadow = 0.0
    for godzina in opady:
        suma_opadow += float(godzina)
    print(f"Suma opadów z całej doby: {suma_opadow}")

    if suma_opadow == 0.0:
        print("Odpowiedź: nie pada")
        return "nie pada"

    elif suma_opadow > 0.0:
        print("Odpowiedź: pada")
        return "pada"

    else:
        print("Odpowiedź: nie wiem")
        return "nie wiem"

def sprawdz_plik(sciezka, data):

    czy_pobierac_api = True

    if not os.path.exists(sciezka):
        print(f"Plik '{sciezka}' nie istnieje.")

    elif os.path.getsize(sciezka) == 0:
        print(f"Plik '{sciezka}' jest pusty.")

    else:
        with open(sciezka, mode="r") as plik:
            dane_z_pliku = json.load(plik)
            for klucz, wartosc in dane_z_pliku.items():
                if klucz == data:
                    print("Podana data była już sprawdzana.")
                    print(f"Dane pobrane z pliku '{sciezka}': ")
                    print(f"W dniu {klucz}: {wartosc}")
                    czy_pobierac_api = False

    # jeśli wyświetli z pliku, to nie pobiera z API
    if czy_pobierac_api:
        return True
    else:
        return False

def zapisz_do_pliku(sciezka, klucz, wartosc):

    # sprawdzamy czy plik istnieje i czy ma zawartość
    if os.path.exists(sciezka) and os.path.getsize(sciezka) > 0:

        # wczytanie pliku
        with open(sciezka, mode="r") as plik:
            dane_z_pliku = json.load(plik)

            #dopisanie nowej lini
            dane_z_pliku[klucz] = wartosc

        # zapisanie do pliku
        with open(sciezka, mode="w") as plik:
            json.dump(dane_z_pliku, plik, indent=4)
    else:

        # jeśli nie ma pliku lub jest pusty
        dane = {
            klucz: wartosc
        }
        with open(sciezka, mode="w") as plik:
            json.dump(dane, plik, indent=4)

    print(f"Zapisane do pliku '{sciezka}'.")