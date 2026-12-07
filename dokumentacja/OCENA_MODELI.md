# Ocena modeli - stan etapu do 05.12.2026

## Co przygotowano

W `badania/zestaw_oceny.json` zapisano 20 syntetycznych profili i 20 pytań z kryteriami
oceny odpowiedzi. Dane nie opisują prawdziwych osób. P01-P10 to zbiór rozwojowy,
P11-P20 są oddzielone do dalszej oceny. Przykłady obejmują różne zainteresowania,
brak matury, kwalifikacje, język studiów i preferencje lokalizacji.

Narzędzie `narzedzia/ocena_modelu.py` porównuje dwa warianty tego samego modelu
`qwen3.5:4b`: `think=false` oraz `think=true`. To dwa ustawienia Qwena,
nie dwa różne modele. Aplikacja używa wariantu bez dodatkowego myślenia.
Zestaw pytań, profil, katalog, kontekst, temperatura i sprzęt są takie same.
Pierwsze wywołanie każdego wariantu zapisuje się osobno jako rozgrzewka.

Raport zawiera nazwę i digest modelu, czasy, medianę, p95, odpowiedzi, poprawność
JSON i zgodność identyfikatorów kierunków z kontekstem. Zgodność identyfikatorów
nie dowodzi prawdziwości całej odpowiedzi. Ocena użyteczności 1-5 i zgodności
treści z bazą wymaga przeglądu przez człowieka i pozostaje niewypełniona.

## Co oznacza etap w toku

T15 trwa w planie od 01 do 11.12, a T16 od 01 do 14.12. Na 05.12 nie ogłaszamy
ich zakończenia. Próba techniczna ma wykazać działanie integracji i możliwość
porównania wariantów. Mała liczba pomiarów nie wystarcza do wiarygodnej oceny p95
ani wskazania najlepszego modelu do wszystkich pytań.

## Dalsza ocena

1. Zamrozić wersję katalogu, modelu i kodu oraz odłożyć zbiór P11-P20.
2. Porównać same reguły, sam LLM i rozwiązanie łączone na tych samych kandydatach.
3. Dla każdej metody ocenić trafność TOP 10 i zebrać ocenę użyteczności 1-5.
4. Ręcznie sprawdzić informacje i policzyć odpowiedzi niezgodne z bazą.
5. Wykonać większą serię czasów po rozgrzewce, odnotować medianę i p95.
6. Zmierzyć szczyt RAM i VRAM, obciążenie oraz zachowanie na CPU i GPU.
7. Po T17 powtórzyć ocenę na niezmienionym zestawie, bez dopasowania reguł do testu.

Nie wpisujemy niezmierzonych wyników ani nie uznajemy odpowiedzi modelu za
zweryfikowane wyłącznie dlatego, że zwrócił poprawny JSON.
