from typing import List, Tuple

class Board:
    source: Tuple[int, ...]
    target: Tuple[int, ...]
    size: int
    path: str

    def __init__(self, path: str):
        self.path = path
        self._read_file()

    def actions(self, state: Tuple[int, ...]) -> List[Tuple[int, ...]]:
        moves = []
        position = state.index(0)
        x, y = position % self.size, position // self.size

        def swap(i: int, j: int) -> Tuple[int, ...]:
            if i > j:
                i, j = j, i
            return state[:i] + (state[j],) + state[i + 1:j] + (state[i],) + state[j + 1:]

        if x != 0:
            moves.append(swap(position, position - 1))

        if x != self.size - 1:
            moves.append(swap(position, position + 1))

        if y != 0:
            moves.append(swap(position, position - self.size))

        if y != self.size - 1:
            moves.append(swap(position, position + self.size))

        return moves


    def _read_file(self):
        source, target = [], []
        with open(f"puzzles/{self.path}", "r") as file:
            for i, row in enumerate(file):
                if i == 0:
                    self.size = int(row)
                elif i <= 2*self.size:
                    if i % 2 == 1:
                        continue
                    for cell in row.strip().split("|")[1:self.size+1]:
                        if cell.strip() == "":
                            source.append(0)
                        else:
                            source.append(int(cell))
                else:
                    if i % 2 == 0:
                        continue
                    for cell in row.strip().split("|")[1:self.size+1]:
                        if cell.strip() == "":
                            target.append(0)
                        else:
                            target.append(int(cell))
        self.source, self.target = tuple(source), tuple(target)