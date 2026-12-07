# Opis systemu - etap do 05.12.2026

## Cel

Kierunek. wspiera kandydata w wyborze studiów. Łączy zainteresowania i mocne strony
z wynikami matury, kwalifikacjami zawodowymi oraz preferencjami lokalizacji i nauki.
Prezentuje TOP 10 propozycji, katalog, mapę i rozmowę z lokalnym doradcą.

## Wymagania funkcjonalne

| ID | Wymaganie i zachowanie w tej wersji |
| --- | --- |
| RF-01 | Utworzenie konta, walidacja e-maila i hasła, logowanie i wylogowanie. |
| RF-02 | Zapis profilu, przedmiotów maturalnych, poziomów, wyników i kwalifikacji. |
| RF-03 | Ankieta 12 pytań, zapis na koncie, ponowne wypełnienie i historia wersji. |
| RF-04 | Katalog uczelni i kierunków z publicznego API RAD-on/POL-on. |
| RF-05 | Ranking TOP 10 i wyjaśnienie dopasowania, niezależne od dostępności LLM. |
| RF-06 | Filtry katalogu, mapa, lokalizacja domu, odległość i zapis ulubionych. |
| RF-07 | Czat LLM z własnym profilem, ankietą i katalogiem oraz pomoc w nawigacji. |
| RF-08 | Automatyczna synchronizacja danych, gdy pełny import ma ponad 24 godziny. |

## Wymagania niefunkcjonalne

| ID | Wymaganie i sposób realizacji |
| --- | --- |
| RNF-01 | Uruchamianie całego środowiska przez Docker Compose. |
| RNF-02 | Trwałość SQLite i modelu między restartami; oddzielne wolumeny. |
| RNF-03 | Izolacja danych kont, hasła scrypt z solą, parametryzowane zapytania. |
| RNF-04 | Powtarzalna punktacja, jawne wagi, odporność katalogu na błąd importu. |

## Główny scenariusz kandydata

1. Kandydat tworzy konto i loguje się.
2. Wpisuje maturę, kwalifikacje oraz lokalizację i zapisuje ankietę.
3. Przegląda ranking, uzasadnienia oraz katalog i mapę.
4. Zapisuje ulubione kierunki.
5. Rozmawia z doradcą i może doprecyzować preferencje.
6. Wraca na konto; profil, ankieta, wybory i rozmowa pozostają zapisane.

## Źródła i ograniczenia

Uczelnie i uprawnione instytucje przekazują informacje do POL-on, a publiczny
katalog jest udostępniany przez API RAD-on. Aplikacja używa `/polon/courses`
i `/polon/institutions`. Pełne odpowiedzi API i daty pobrania są zapisywane w SQLite.
Zestaw startowy 140 kierunków pozwala uruchomić aplikację przed pełnym importem.
Współrzędne miejscowości pochodzą z lokalnego zestawu GeoNames (CC BY 4.0).

Nie oznacza to posiadania aktualnych progów, opłat i wszystkich warunków rekrutacji.
Wymagania trzeba weryfikować w źródłach uczelni. Brak biologii sam w sobie nie jest
automatyczną odmową studiowania medycyny. Mapa wskazuje miejscowości, nie kampusy,
a odległość jest liczona w linii prostej. Ranking jest heurystyką, nie prognozą przyjęcia.

## Co pozostaje na dalszą część harmonogramu

Pełna porównawcza ocena reguł, LLM i podejścia łączonego, ocena przez użytkowników,
większa seria pomiarów czasu i RAM/VRAM, ponowna ocena po poprawkach oraz końcowa
dokumentacja i odbiór projektu w styczniu.
