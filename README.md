# Kierunek. - wersja postępu do 05.12.2026

System rekomendacji kierunków studiów wspiera kandydata w wyborze studiów
na podstawie jego wyników i preferencji. Stan prac do **5 grudnia 2026 r.**
obejmuje zadania T01-T14 i wstępną dokumentację T18. T15-T16 są w toku;
końcowa ocena jakości i wydajności nie jest uznana za zakończoną.

Wersję przygotowano i sprawdzono 07.12.2026. Data 05.12 oznacza granicę zakresu,
a nie datę wykonania pomiarów lub tworzenia commitów.

## Uruchomienie

Zainstaluj i włącz Docker Desktop (Windows: WSL 2, kontenery Linux).
Na Linux można użyć Docker Engine z Compose. Nie trzeba instalować Pythona ani Ollamy.

```powershell
git clone https://github.com/JakubChmiel1/rekomendacje_studia_progres.git
cd rekomendacje_studia_progres
docker compose up --build -d --wait
```

Otwórz **http://localhost:8502**. Pierwsze uruchomienie pobiera obrazy i model
`qwen3.5:4b`, więc wymaga internetu. Na karcie NVIDIA można użyć:

```powershell
docker compose -f compose.yaml -f compose.gpu.yaml up --build -d --wait
```

Aplikacja przechowuje bazę i model w wolumenach Dockera.
Repozytorium nie zawiera prywatnej bazy, haseł ani tokenów. Utwórz własne konto.
Nie ma panelu administratora ani domyślnego konta admin.

## Co już działa

- Rejestracja i logowanie, własny profil, wyniki matury i kwalifikacje zawodowe.
- Ankieta 12 pytań, ponowne wypełnienie i historia wersji odpowiedzi.
- Katalog RAD-on/POL-on, automatyczny pełny import po przekroczeniu 24 godzin.
- Deterministyczny ranking TOP 10 z procentem dopasowania i uzasadnieniem.
- Filtry, mapa miejscowości uczelni, wybór lokalizacji domu i ulubione.
- Lokalny doradca Qwen z kontekstem profilu i katalogu, historia rozmowy,
  pomoc w nawigacji i kontrolowane preferencje wpływające na ranking.
- SQLite i model przechowywane w trwałych wolumenach Dockera.

Punktację liczy Python, a nie LLM. Identyczne dane wejściowe dają taką samą punktację.
Procent dopasowania nie jest prawdopodobieństwem przyjęcia na studia.

## Testy i rozpoczęta ocena

```powershell
docker compose exec -T app python -m unittest discover -s tests -v
```

Testy używają baz tymczasowych. Zestaw 20 syntetycznych profili i 20 pytań jest
w `badania/zestaw_oceny.json`. P01-P10 to próby rozwojowe, P11-P20 pozostają do oceny.
Pilotaż porównuje ten sam Qwen z włączonym i wyłączonym trybem myślenia:

```powershell
docker compose exec -T app python -m narzedzia.ocena_modelu --limit 2 --powtorzenia 2 --output /tmp/ocena-modelu.json
docker compose cp app:/tmp/ocena-modelu.json ./badania/wyniki_lokalne/ocena-modelu.json
```

Przed kopiowaniem utwórz lokalny folder `badania/wyniki_lokalne`.
Raport zawiera czasy, rozgrzewkę, parametry i odpowiedzi. Oceny użyteczności
oraz zgodności z bazą uzupełnia człowiek. Pilotaż nie jest końcową oceną T15-T16.

## Dane i zatrzymanie

`sqlite_data` i `ollama_data` są osobnymi wolumenami tej wersji.
Po przygotowaniu obrazów i modelu profil, katalog, ranking i czat mogą działać
bez internetu; aktualizacja API i podkład mapy wymagają połączenia.

```powershell
docker compose down
```

Polecenie zachowuje dane. `docker compose down -v` usuwa bazę i pobrany model.
Publiczny hosting i tunele nie należą do tej wersji etapu.

## Dokumentacja

- [Dokumentacja projektu inżynierskiego (Word)](dokumentacja/Dokumentacja_projektu_do_05_12_2026.docx)
- [Zakres i stan zadań na 05.12](dokumentacja/ZAKRES_05_12.md)
- [Opis systemu i wymagania](dokumentacja/OPIS_SYSTEMU.md)
- [Architektura i przebieg działania](dokumentacja/ARCHITEKTURA.md)
- [Plan oraz ograniczenia oceny modeli](dokumentacja/OCENA_MODELI.md)
- [Raport sprawdzenia działania](dokumentacja/WERYFIKACJA.md)
- [Opis SQLite, danych i algorytmu](BAZA_DANYCH.md)
- [PDF do przedstawienia postępu](dokumentacja/Postep_projektu_do_05_12_2026.pdf)

Osobny wariant harmonogramu ze skróceniem około 3 razy zadań etapu do 05.12.2026:
[plik GanttProject](dokumentacja/harmonogram/harmonogram_skrocony_3x.gan)
oraz [PDF z eksportu GanttProject](dokumentacja/harmonogram/harmonogram_skrocony_3x.pdf).
Nakład tego etapu wynosi 37 h, a całego projektu 75 h. Wszystkie zadania mają nakłady w pełnych godzinach.
Daty kamieni milowych M1 (27.10.2026), M2 (26.11.2026) i oddania M3 (18.01.2027)
pozostają bez zmian. Zadania T15-T17 i T19-T20 zachowują oryginalne terminy.
Plan odniesienia i diagram postępu do 05.12 pozostają bez zmian; wariant
nie zwiększa zapisanych procentów wykonania.
Kolory, symbole, numeracja i oznaczenia zadań są zachowane jak w oryginale.

## Materiały do omówienia projektu

Ogólne omówienie Gantta, dokumentacji i aplikacji jest przeznaczone na maksymalnie
10 minut dla całej grupy; może je przedstawić jedna osoba. Osobne materiały opisują
zakresy prac pięciu osób według przydziałów w skróconym harmonogramie.
Opisy są napisane prostym językiem. Zrzuty kodu w materiałach nie pokazują kursora myszy.

- [Ogólne omówienie projektu (2 strony)](dokumentacja/prezentacja/Scenariusz_prezentacji_zespolu.pdf)
- [Najważniejsze fragmenty kodu ze zrzutami VS Code i opisem (Word, 5 stron)](dokumentacja/prezentacja/Kod_do_prezentacji.docx)
- [Najważniejsze fragmenty kodu ze zrzutami VS Code i opisem (PDF, 5 stron)](dokumentacja/prezentacja/Kod_do_prezentacji.pdf)
- [Jakub Chmiel — wymagania i ranking](dokumentacja/prezentacja/Prezentacja_Jakub_Chmiel.pdf)
- [Jakub Czarnik — architektura, konta i dokumentacja](dokumentacja/prezentacja/Prezentacja_Jakub_Czarnik.pdf)
- [Błażej Gołda — ankieta, katalog i mapa](dokumentacja/prezentacja/Prezentacja_Blazej_Golda.pdf)
- [Kornel Barć — API i integracja LLM](dokumentacja/prezentacja/Prezentacja_Kornel_Barc.pdf)
- [Kamil Harczuk — Docker, integracja i testy](dokumentacja/prezentacja/Prezentacja_Kamil_Harczuk.pdf)

Każda część indywidualna ma 1 stronę. Materiały dotyczą zakresu do 05.12.2026;
przywołane pomiary techniczne wykonano 07.12.2026. Termin oddania to 18.01.2027.
Rzeczywiste zrzuty kodu z Visual Studio Code są także zapisane jako
[osobne obrazy PNG](dokumentacja/prezentacja/screeny_vscode/).

Pracujemy na `main`. Przed zmianami wykonaj `git pull --ff-only`, po zmianach
sprawdź aplikację i wyślij mały commit.
