from typing import Set, List, Tuple, Deque
from board.board import Board

from collections import deque
from datetime import datetime
import math

class Bidirectional_search:
    board: Board
    time: float
    path: List[Tuple[int, ...]]
    discovered: int

    def __init__(self, board: Board):
        self.board = board
        self.discovered = 0
        self.path = []

    def solve(self) -> List[Tuple[int, ...]] | False:
        start = datetime.now()
        path = self._search()
        self.time = (datetime.now() - start).total_seconds()
        return path
    
    def _search(self) -> List[Tuple[int, ...]] | False:
        start, goal = self.board.source, self.board.target

        if start == goal:
            return [start]
        
        frontier_1, frontier_2 = deque([start]), deque([goal])
        visited_1, visited_2 = {start: None}, {goal: None}

        while len(frontier_1) != 0 and len(frontier_2) != 0:
            meeting_node = self.expand_frontier(frontier_1, visited_1, visited_2)
            if meeting_node:
                return self._reconstruct_path(meeting_node, visited_1, visited_2)

            meeting_node = self.expand_frontier(frontier_2, visited_2, visited_1)
            if meeting_node:
                return self._reconstruct_path(meeting_node, visited_1, visited_2)

        return False

    def _reconstruct_path(self, meeting_node: Tuple[int, ...], visited_1: Set[Tuple[int, ...]], visited_2: Set[Tuple[int, ...]]):
        begin_path = [meeting_node]
        current_node = meeting_node

        while visited_1[current_node] is not None:
            current_node = visited_1[current_node]
            begin_path.append(current_node)
        
        begin_path = list(reversed(begin_path))

        end_path = []
        current_node = meeting_node
        while visited_2[current_node] is not None:
            current_node = visited_2[current_node]
            end_path.append(current_node)
        
        self.path = begin_path + end_path
        return self.path


    def expand_frontier(self, frontier: Deque, visited_this_side: Set[Tuple[int, ...]], visited_other_side: Set[Tuple[int, ...]]):
        current = frontier.popleft()
        self.discovered += 1

        for neighbour in self.board.actions(current):
            if neighbour not in visited_this_side:
                visited_this_side[neighbour] = current
                frontier.append(neighbour)
                if neighbour in visited_other_side:
                    return neighbour
        
        return None
    
    def statistics(self) -> None:
        print(f"Moves: {len(self.path)-1}")
        print(f"Discovered nodes: {self.discovered}")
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