# Retro-Tech Expedition

Dwujęzyczna gra terminalowa PL/EN napisana w Pythonie 3.11. Gracz prowadzi
łazik badawczy przez tekstowy świat 2D, zarządza energią, SUNCOIN, ekwipunkiem,
umiejętnościami i reputacją, rozmawia z postaciami oraz podróżuje między trzema planetami:
Marsem, Europą i Wenus.

Gra działa w całości w terminalu. Nie ma mapy graficznej: komenda `ATLAS`
pokazuje pozycję, kierunki, odległości, usługi, ostrzeżenia i sugestię
najbliższej pomocy. Sektory planet są duże: każdy scenariusz startuje od
`100 x 100` pól, a własny sektor można ustawić do `150 x 150`. Jeden punkt
współrzędnych oznacza kilka kilometrów trasy w świecie gry.

W grze są nazwane lokacje, m.in. Heliopolis, Bazar Solarny, Złomowisko Łazików,
Aurelion na Europie, Galeria Lustrzanego Lodu, Opera Mgielna i Wysoka Ambasada.
Dialogi z postaciami pokazują tylko te opcje, na które pozwala aktualny ekwipunek,
umiejętność, reputacja lub liczba SUNCOIN.

## Uruchomienie

W katalogu projektu uruchom:

```bash
python main.py
```

albo w systemie Windows, jeśli używasz launchera Pythona:

```bash
py -3.11 main.py
```

Opcjonalny test struktur:

```bash
python main.py --self-test
```

## Przed wysłaniem

Do repozytorium konkursowego dodaj tylko:

- `main.py`
- `README.md`

Pozostałych plików i folderów roboczych nie wysyłaj. Projekt nie potrzebuje
instalowania pakietów ani połączenia z Internetem.

Przed oddaniem warto uruchomić:

```bash
py -3.11 -m py_compile main.py
py -3.11 main.py --self-test
```

Jeśli terminal źle pokazuje polskie znaki, w trakcie gry wpisz `ASCII`.

## Przykładowy krótki przebieg

Jeśli uruchamiasz grę pierwszy raz:

1. Uruchom `python main.py`.
2. Wybierz język.
3. Wybierz `Trening Erazma (zalecany)` i zostaw domyślne parametry Enterem.
   Nie musisz samodzielnie wymyślać współrzędnych: domyślne wartości są dobrane
   tak, żeby od razu pokazać duży sektor, lokacje i cel wyprawy.
4. Po starcie wpisz kolejno:

```text
SHOP
1
TALK
1
1
ATLAS
DRIVE
1
SCAN
INV
SKILLS
QUIT
```

Ta ścieżka pokazuje handel, dialog z efektem, sektor 2D, granice świata,
zasoby, przejazd łazikiem, skan, ekwipunek, umiejętności, zdarzenia oraz
raport końcowy.

Granice sektora można szybko sprawdzić tak: podczas konfiguracji treningu ustaw
`Start Y` na `0`, po starcie wpisz `N`. Łazik nie wyjedzie poza sektor i straci
1 energię za manewr przy granicy.

## Wymagania

- Python 3.11
- Brak zewnętrznych bibliotek
- Brak połączenia z Internetem

## Sterowanie

- `N`, `S`, `E`, `W` - ruch łazika
- `HELP` / `POMOC` - krótka podpowiedź, co można zrobić teraz
- `DRIVE` / `JEDZ` / `AUTO` - szybki przejazd do znanej lokacji na tej samej planecie
- `SCAN` - skan celu i najbliższego sygnału
- `ATLAS` / `RADAR` - tekstowa nawigacja bez mapy graficznej
- `INV` / `EKWIPUNEK` - ekwipunek, SUNCOIN i moduły
- `SKILLS` / `UMIEJETNOSCI` - umiejętności i reputacja
- `TALK` / `ROZMOWA` - dialogi z postaciami
- `SHOP` / `SKLEP` - sklepy, naprawy i trening
- `REST` - odpoczynek
- `TRAVEL` / `PODROZ` - podróż między planetami z portów
- `LANG` - zmiana języka
- `ASCII` - awaryjne przełączenie polskich znaków, jeśli terminal źle je wyświetla
- `QUIT` - zakończenie wyprawy

Aktywna gra uruchamia się z pliku `main.py`.
