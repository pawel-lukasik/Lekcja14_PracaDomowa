# Napisz program, który sprawdzi, czy danego dnia będzie padać. Użyj do tego poniższego API. Aplikacja ma działać następująco:
#
# Program pyta dla jakiej daty należy sprawdzić pogodę. Data musi byc w formacie YYYY-mm-dd, np. 2022-11-03. W przypadku nie podania daty, aplikacja przyjmie za poszukiwaną datę następny dzień.
# Aplikacja wykona zapytanie do API w celu poszukiwania stanu pogody.
# Istnieją trzy możliwe informacje dla opadów deszczu:
# Będzie padać (dla wyniku większego niż 0.0)
# Nie będzie padać (dla wyniku równego 0.0)
# Nie wiem (gdy wyniku z jakiegoś powodu nie ma lub wartość jest ujemna)
# Wyniki zapytań powinny być zapisywane do pliku. Jeżeli szukana data znajduje sie juz w pliku, nie wykonuj zapytania do API, tylko zwróć wynik z pliku.
#
# URL do API:
# https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&hourly=rain&daily=rain_sum&timezone=Europe%2FLondon&start_date={searched_date}&end_date={searched_date}
#
# W URL należy uzupełnić parametry: latitude, longitude oraz searched_date

from utils import pobierz_dane_z_api, czy_pada, przywitanie, zapisz_do_pliku, sprawdz_plik
from datetime import date, timedelta

if __name__ == "__main__":

    sciezka_do_pliku = "dane.json"

    # wyświetl informacje początkowe
    przywitanie()

    # pobierz datę od użytkownika
    data = input("Podaj datę w formacie YYYY-MM-DD: ")

    # jeśli uzytkownik nic nie wpisze i nacisnie enter aplikacja za datę przyjmie następny dzien
    if data == "":
        jutro = date.today() + timedelta(days=1)
        data = jutro.strftime("%Y-%m-%d")
        print(f"Nie podałeś daty. Przyjmuję za datę dzień jutrzejszy: {data}")

    # sprawdź czy plik z danymi istnieje, czy ma zawartość, czy była już podawana taka data
    if sprawdz_plik(sciezka_do_pliku, data):

        # jeśli nie ma pliku lub data nie była jeszcze sprawdzana, to pobierz dane z API
        dane_opady = pobierz_dane_z_api(data)

        # sprawdzamy czy odpowiedź z api jest prawidłowa, jeśli nie, to nie wykonujemy dalej kodu
        if dane_opady:

            # sprawdz sumę opadów i daj odpowiedź czy pada
            wynik = czy_pada(dane_opady)

            # zapisz nowe dane do pliku
            zapisz_do_pliku(sciezka_do_pliku, data, wynik)