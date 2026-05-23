from typing import Tuple
import math

class Heuristic:
    def __init__(self, target: Tuple[int, ...]):
        self.size = int(math.sqrt(len(target)))
        self.target_pos = {value: i for i, value in enumerate(target)}

    def calculate(self, board: Tuple[int, ...]) -> int:
        value = 0
        for i, tile in enumerate(board):
            if tile == 0:
                continue

            x1, y1 = i % self.size, i // self.size
            j = self.target_pos[tile]
            x2, y2 = j % self.size, j // self.size

            value += abs(x1 - x2) + abs(y1 - y2)

        return value