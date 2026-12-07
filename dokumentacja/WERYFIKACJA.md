# Weryfikacja etapu

Data zakresu: **05.12.2026**. Faktyczna weryfikacja: **07.12.2026**.
Wersja wywodzi się z commitu `7788100` oryginalnego projektu. Treść plików widoków
i stylów jest identyczna po normalizacji końców wierszy; manifest jest w `pochodzenie_wersji.json`.

## Wyniki sprawdzenia

- Zbudowano obraz `rekomendacje-studiow-progres-app` z dołączonych źródeł.
- Docker Compose uruchomił aplikację na `http://localhost:8502`.
- Aplikacja i Ollama mają stan healthy; usługa synchronizacji działa.
- Endpoint `/_stcore/health` zwrócił HTTP 200 i `ok`.
- **43 testy zakończone powodzeniem**; czas serii 21.823 s.
- Testy objęły konta, walidację, izolację danych, ankietę, ranking, interfejs,
  migracje, import, paginację i synchronizację. Wywołania LLM w testach jednostkowych
  są zastępowane kontrolowanymi odpowiedziami; osobno wykonano rzeczywisty pilotaż.
- Wszystkie 20 profili syntetycznych przeszło rzeczywiste funkcje walidacji i zapisu.
- Zapis próbny SQLite odczytano po zakończeniu pierwszego kontenera w drugim
  kontenerze korzystającym z tego samego wolumenu. Plik próbny usunięto.
- Sprawdzono składnię wariantu Compose CPU i GPU. Próbę LLM wykonano na GPU.

## Rzeczywisty import publicznego API

Nowa baza zaczęła bez kont i prywatnych danych starego projektu.
Automatyczna synchronizacja 07.12.2026 pobrała **841 instytucji,
11717 kierunków i 18095 wariantów studiów**.
Tabela relacyjna uczelni zawiera 778 wpisów; instytucje bez oferty
pozostają również w pełnych danych źródłowych API. Liczby opisują rzeczywisty
odczyt z 07.12, a nie historyczny stan RAD-on na 05.12.

## Pilotaż wariantów Qwena

Model: `qwen3.5:4b`, format GGUF, kwantyzacja Q4_K_M.
Sprzęt: NVIDIA GeForce RTX 4060 Ti, 8 GB VRAM; przetwarzanie 100% GPU.
Kontekst 8192, temperatura 0,2, seed 42, limit generacji 950 tokenów.
Dwa pytania na profilach rozwojowych P01-P02, po dwa powtórzenia na wariant.
Pierwsze wywołanie każdego wariantu to rozgrzewka poza poniższą statystyką.

| Wariant | Liczba prób | Mediana | p95 próbki | Poprawny JSON |
| --- | --- | --- | --- | --- |
| Myślenie wyłączone | 4 | 1.515 s | 2.330 s | 4/4 |
| Myślenie włączone | 4 | 13.815 s | 14.054 s | 0/4 |

W wariancie z myśleniem generacja doszła w tych próbach do limitu 950 tokenów
i nie otrzymano poprawnego JSON. Wynik pokazuje ograniczenie danej konfiguracji,
nie dowodzi ogólnie gorszej jakości modelu. Wariant bez myślenia zwrócił poprawne
struktury i identyfikatory z kontekstu. Pozostawiono go w działającej aplikacji.

Próba 4 odpowiedzi na wariant jest zbyt mała do końcowego wniosku o p95.
Nie wykonano końcowej oceny użyteczności 1-5, trafności TOP 10, pełnej oceny
zgodności treści ani szczytów RAM/VRAM. Pola semantyczne w raporcie pozostają puste.
Nie potwierdzono uruchomienia na drugim fizycznym komputerze; test kontenerów
na tym samym komputerze nie jest takim dowodem. T15-T16 pozostają w toku.

## Dowody

- `dowody/testy.txt` - rzeczywisty wynik serii unittest.
- `dowody/stan-aplikacji.json` - stan importu i liczby rekordów nowej bazy.
- `dowody/pilotaz-modelu.json` - parametry, digest, czasy i odpowiedzi pilotażu.
- `harmonogram/plan_odniesienia.gan` - niezmieniony plan odniesienia.
- `harmonogram/postep_05_12.gan` - osobny widok technicznego postępu tego etapu.

PDF jest materiałem do przedstawienia etapu prac. Nie jest końcowym odbiorem
projektu i nie zawiera deklaracji wykonania przyszłych zadań styczniowych.
