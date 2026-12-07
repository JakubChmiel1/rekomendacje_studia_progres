# Architektura i działanie

## Elementy środowiska

```mermaid
flowchart LR
  K[Kandydat w przeglądarce] --> S[Streamlit: ta sama aplikacja Kierunek.]
  S --> P[Python: konta, dane, ranking, walidacja]
  P --> DB[(SQLite w wolumenie)]
  P --> O[Ollama: Qwen3.5 4B]
  U[Usługa aktualizacji] --> API[Publiczne API RAD-on]
  U --> DB
```

- `app` uruchamia Python i Streamlit; port lokalny tej kopii to 8502.
- `ollama` uruchamia lokalny model `qwen3.5:4b` w wewnętrznej sieci Dockera.
- `model-init` pobiera model przy pierwszym uruchomieniu, potem kończy z kodem 0.
- `aktualizacja-danych` kontroluje wiek importu i aktualizuje katalog w tle.
- SQLite jest biblioteką wewnątrz procesu Python, a nie osobnym serwerem.

## Moduły aplikacji

| Plik | Rola |
| --- | --- |
| `app/streamlit_app.py`, `widoki.py`, `styl.css` | Logowanie i widoki aplikacji. |
| `app/konta.py`, `dane.py` | Konta, walidacja i dane zalogowanego kandydata. |
| `app/database.py`, `schemat.sql`, `migracje/` | SQLite i migracje schematu. |
| `app/radon.py`, `synchronizacja.py` | Publiczny katalog i synchronizacja po 24 h. |
| `app/rekomendacje.py` | Deterministyczne reguły i TOP 10. |
| `app/geo.py`, `mapa.py` | Lokalizacja i odległość w linii prostej. |
| `app/doradca.py` | Kontekst z bazy, wywołanie Ollamy i walidacja odpowiedzi. |

## Dane i relacje

```mermaid
erDiagram
  uzytkownicy ||--|| profile_kandydatow : posiada
  uzytkownicy ||--o{ wyniki_matur : zapisuje
  uzytkownicy ||--o{ kwalifikacje_kandydatow : zapisuje
  uzytkownicy ||--o{ wersje_ankiety : wypelnia
  uzytkownicy ||--o{ wiadomosci_czatu : prowadzi
  uzytkownicy ||--o{ ulubione : wybiera
  uczelnie ||--o{ kierunki_studiow : prowadzi
  kierunki_studiow ||--o{ warianty_studiow : obejmuje
  warianty_studiow ||--o{ ulubione : wskazuje
```

Pełna lista tabel, pól i mapowania API jest w `BAZA_DANYCH.md`.

## Punktacja i czat

Domyślne wagi wynoszą: zainteresowania 40%, przygotowanie przedmiotowe 30%,
mocne strony 15% i preferencje 15%. Każdy kierunek otrzymuje wynik na podstawie
tych samych reguł. Preferencje z czatu są oddzielone od ankiety i wyników matury.

LLM otrzymuje własny profil, ankietę, kwalifikacje, TOP 10, do 5 dodatkowych ofert
pasujących do pytania oraz ograniczoną historię rozmowy. Nie trenujemy modelu
na danych kandydatów. Nie przekazujemy mu haseł ani danych innych kont.
Model zwraca JSON walidowany schematem. Python przyjmuje wyłącznie dozwolone
preferencje i ponownie przelicza ranking; LLM nie nadaje dowolnych procentów.

## Zakres zachowany z oryginału

Kod i style widoków zachowano bez zmian funkcjonalnych. Zmienione nazwy Compose,
obrazu i portu izolują tylko drugą instalację. Sumy treści plików interfejsu
i commit źródłowy zapisano w `pochodzenie_wersji.json`.
