# Problem N-Puzzle

Projekt to w pełni działająca aplikacja konsolowa w języku Python, służąca do rozwiązywania klasycznego problemu N-Puzzle (np. 8-puzzle, 15-puzzle). Program potrafi znaleźć optymalną lub dopuszczalną ścieżkę od ułożenia początkowego do ułożenia docelowego, wykorzystując dwa popularne algorytmy przeszukiwania grafów.

## 🚀 Funkcje

- **Algorytm A star** z wykorzystaniem heurystyki Odległości Manhattan.
- **Przeszukiwanie dwukierunkowe (Bidirectional Search)** opierające się na algorytmie BFS, przeszukujące graf jednocześnie od strony stanu początkowego i docelowego.
- Zbieranie i wyświetlanie **statystyk** wykonania (czas działania, liczba wykonanych ruchów, liczba odwiedzonych węzłów).
- Możliwość opcjonalnego **wypisania pełnej ścieżki**  w terminalu.

## 🛠 Wymagania

- **Python 3.10** lub nowszy (kod wykorzystuje instrukcję `match/case` wprowadzoną w Pythonie 3.10).
- Brak dodatkowych zewnętrznych bibliotek (projekt opiera się na wbudowanych modułach m.in. `heapq`, `collections`, `datetime`, `argparse`).

## 📁 Struktura projektu

- `main.py` - Główny skrypt odpowiadający za parsowanie argumentów i uruchamianie algorytmów.
- `board/board.py` - Klasa zarządzająca planszą, odpowiadająca za wczytywanie plików i generowanie możliwych stanów sąsiednich (przesunięcia pustego pola: góra, dół, lewo, prawo).
- `heuristic/heuristic.py` - Moduł zawierający kalkulację dystansu Manhattan dla algorytmu A*.
- `algorithms/a_star.py` - Implementacja algorytmu A-star.
- `algorithms/bidirectional.py` - Implementacja przeszukiwania dwukierunkowego.

## 💻 Instrukcja uruchamiania

Aplikację uruchamiamy z poziomu wiersza poleceń, używając skryptu `main.py`.

```bash
python main.py -f <nazwa_pliku> -a <typ_algorytmu> [-p]
```

### Dostępne argumenty

- `-f` / `--file` **(Wymagany)**: Nazwa pliku z układanką. Skrypt automatycznie szuka go w katalogu `puzzles/` (np. podanie `test.txt` otworzy `puzzles/test.txt`).
- `-a` / `--algorithm` **(Wymagany)**: Wybór algorytmu.
  - `A*` - dla algorytmu A-Star.
  - `Bi` - dla przeszukiwania dwukierunkowego.
- `-p` / `--path` *(Opcjonalny)*: Flaga, która nakazuje programowi wypisanie w konsoli każdego kroku od stanu początkowego do końcowego po znalezieniu rozwiązania.

### Przykłady użycia

```bash
# Uruchomienie algorytmu A* z wypisaniem pełnej ścieżki
python main.py -f 03.txt -a "A*" -p

# Uruchomienie algorytmu Bidirectional Search
python main.py -f 02.txt -a "Bi"
```

## 📝 Format pliku wejściowego

Pliki z planszami **muszą** znajdować się w folderze `puzzles/` w głównym katalogu projektu.

Zgodnie z wbudowanym parserem w klasie `Board`, plik txt musi zachować ścisłą strukturę „tabeli” rysowanej za pomocą znaków `|`. Puste pole reprezentowane jest przez spację wewnątrz komórki (wewnętrznie przetwarzane jako `0`).
Pierwsza linia pliku definiuje rozmiar boku - `N`. Następnie zdefiniowany jest stan początkowy, a pod nim stan docelowy.

### Przykład pliku (`puzzles/example.txt`) dla planszy 3x3 (8-puzzle)

```text
3
-------
|8|6|7|
-------
|2|5|4|
-------
|3| |1|
-------
-------
|1|2|3|
-------
|4|5|6|
-------
|7|8| |
-------
```

