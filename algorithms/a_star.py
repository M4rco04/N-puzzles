from typing import Dict, Set, List, Tuple
from board.board import Board
from heuristic.heuristic import Heuristic

from datetime import datetime
import heapq
import math


class A_star:
    board: Board
    parent: Dict[Tuple[int, ...], Tuple[int, ...]]
    visited: Set[Tuple[int, ...]]
    time: float
    moves: int
    path: List[Tuple[int, ...]]
    heuristic: Heuristic  # Dodane pole dla instancji heurystyki

    def __init__(self, board: Board):
        self.board = board
        self.parent = dict()
        self.visited = set()
        self.moves = 0
        self.heuristic = Heuristic(self.board.target)

    def solve(self) -> List[Tuple[int, ...]] | False:
        start = datetime.now()
        path = self._search()
        self.time = (datetime.now() - start).total_seconds()
        return path

    def _reconstruct_path(self, end) -> List[Tuple[int, ...]]:
        path = []
        current = end
        while self.parent[current] is not None:
            self.moves += 1
            path.append(current)
            current = self.parent[current]

        path.append(self.board.source)
        self.path = path

        return reversed(path)

    def _search(self) -> List[Tuple[int, ...]] | False:
        frontier = []
        g, f = dict(), dict()

        start = self.board.source

        g[start] = 0
        f[start] = self.heuristic.calculate(start)
        self.parent[start] = None

        count = 0
        heapq.heappush(frontier, (f[start], count, start))

        while frontier:
            _, _, current = heapq.heappop(frontier)

            if current in self.visited:
                continue
            self.visited.add(current)

            if current == self.board.target:
                return self._reconstruct_path(current)

            for neighbour in self.board.actions(current):
                tentative_score = g[current] + 1

                if neighbour not in g or tentative_score < g[neighbour]:
                    g[neighbour] = tentative_score
                    f_score = tentative_score + self.heuristic.calculate(neighbour)
                    f[neighbour] = f_score
                    self.parent[neighbour] = current

                    count += 1
                    heapq.heappush(frontier, (f_score, count, neighbour))
        self.path = None
        return False

    def statistics(self) -> None:
        print(f"Moves: {self.moves}")
        print(f"Discovered nodes: {len(self.visited)}")
        print(f"Spent time: {self.time}")

    def print_path(self) -> None:
        if self.path is None:
            print("Brak rozwiązania")
            return

        size = int(math.sqrt(len(self.board.source)))

        for board in self.path:
            for row_start in range(0, len(board), size):
                row = board[row_start:row_start + size]
                print(" ".join(str(x) if x != 0 else " " for x in row))
            print()