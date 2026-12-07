# Zakres według Gantta na 05.12.2026

To wydzielony etap tego samego projektu Kierunek., nie nowa aplikacja.
Granicą zakresu jest 05.12.2026; przygotowanie i weryfikacja tej wersji odbyły się
07.12.2026. Nie odtwarzamy rzeczywistych godzin ani wcześniejszych commitów.

Wykres odniesienia: `harmonogram/plan_odniesienia.gan` (ostatnia otrzymana wersja).
Oryginalny plik zachowuje wcześniejszy wpis postępu do T05. Poniższe zestawienie
opisuje zakres niniejszego etapu, a nie podmienia historycznego planu bazowego.

| Zadanie | Termin w planie | Zakres na 05.12 |
| --- | --- | --- |
| T01 - Uzgodnić wymagania i scenariusze odbioru | 2026-10-13 - 2026-10-19 | Dostarczone w tym etapie |
| T02 - Sprawdzić API i porównać modele LLM | 2026-10-20 - 2026-10-26 | Dostarczone w tym etapie |
| T03 - Zaprojektować architekturę i schemat SQLite | 2026-10-20 - 2026-10-26 | Dostarczone w tym etapie |
| T04 - Przygotować makiety paneli i przebieg ankiety | 2026-10-20 - 2026-10-26 | Dostarczone w tym etapie |
| M1 - Specyfikacja i projekt gotowe | 2026-10-27 - 2026-10-27 | Dostarczone w tym etapie |
| T05 - Uruchomić Docker, SQLite i model w Ollamie | 2026-10-20 - 2026-10-26 | Dostarczone w tym etapie |
| T06 - Wykonać konta i profil z wynikami kandydata | 2026-10-27 - 2026-11-04 | Dostarczone w tym etapie |
| T07 - Pobrać i ujednolicić oferty studiów z API | 2026-10-27 - 2026-11-04 | Dostarczone w tym etapie |
| T08 - Zbudować zapisywaną ankietę i katalog ofert | 2026-10-27 - 2026-11-04 | Dostarczone w tym etapie |
| T09 - Zbudować ranking i zestaw profili do oceny | 2026-11-05 - 2026-11-16 | Dostarczone w tym etapie |
| T10 - Zintegrować i sprawdzić główny scenariusz MVP | 2026-11-17 - 2026-11-20 | Dostarczone w tym etapie |
| T11 - Usunąć blokery MVP w rezerwie integracyjnej | 2026-11-23 - 2026-11-25 | Dostarczone w tym etapie |
| M2 - Pierwszy działający przyrost odebrany | 2026-11-26 - 2026-11-26 | Dostarczone w tym etapie |
| T12 - Rozbudować reguły rankingu i ocenę ograniczeń | 2026-11-17 - 2026-11-27 | Dostarczone w tym etapie |
| T13 - Zintegrować wybrany LLM z bazą i profilem | 2026-11-17 - 2026-11-30 | Dostarczone w tym etapie |
| T14 - Dodać filtry, mapę odległości i ulubione | 2026-11-05 - 2026-11-18 | Dostarczone w tym etapie |
| T15 - Ocenić jakość LLM i sprawdzić integrację | 2026-12-01 - 2026-12-11 | W toku; bez końcowego wyniku oceny |
| T16 - Porównać modele LLM: szybkość i RAM/VRAM | 2026-12-01 - 2026-12-14 | W toku; bez końcowego wyniku oceny |
| T17 - Poprawić błędy i powtórzyć ocenę oraz odbiór | 2026-12-15 - 2027-01-05 | Poza tym etapem |
| T18 - Opisać architekturę, algorytm i uruchomienie | 2026-11-17 - 2026-11-25 | Dostarczone w tym etapie |
| T19 - Zamknąć dokumentację i przygotować demonstrację | 2027-01-07 - 2027-01-12 | Poza tym etapem |
| T20 - Wykorzystać końcową rezerwę na poprawki | 2027-01-13 - 2027-01-15 | Poza tym etapem |
| M3 - Projekt i dokumentacja gotowe do oddania | 2027-01-18 - 2027-01-18 | Poza tym etapem |

## Dowody realizacji

- T01-T05: wymagania i architektura w dokumentacji; wybór modelu, środowisko Docker,
  zachowane widoki i uruchamialna aplikacja. Próba wariantów jest osobno w raporcie.
- T06-T08: konta, profil, SQLite, importer i wersjonowana ankieta w istniejących modułach.
- T09: ranking oraz dołączony, jawnie syntetyczny zestaw 20 profili i 20 pytań.
- T10-T11 / M2: scenariusze konta, formularzy i rankingu sprawdzane testami integracji.
  T11 to zaplanowana rezerwa, nie osobny ekran ani deklaracja zużycia 3,6 h.
- T12-T14: reguły, kontekst LLM, walidowane preferencje, filtry, mapa i ulubione.
- T18: opis systemu, architektury, bazy i uruchomienia dołączony do repozytorium.
- T15-T16: rozpoczęta weryfikacja i pilotaż. Pełne wyniki pozostają do wykonania.

Stan technicznego sprawdzenia, liczby testów i ograniczenia są w `WERYFIKACJA.md`.
PDF prezentujący postęp jest opisem działającej wersji, nie protokołem odbioru
przez prowadzącego ani dowodem wdrożenia na drugim fizycznym komputerze.

Osobny widok postępu: `harmonogram/postep_05_12.gan`. T15-T16 pozostawiono bez procentowej deklaracji zakończenia.
