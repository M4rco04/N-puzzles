from board.board import Board
from algorithms.a_star import A_star
from algorithms.bidirectional import Bidirectional_search

import argparse

def main():
    parser = argparse.ArgumentParser(description="Rozwiązywanie problemu N-Puzzels")
    parser.add_argument("-f", "--file", help="Plik, z którego wczytywane są puzzle")
    parser.add_argument("-a", "--algorithm", help="Algorym, który rozwiąże problem (A*, Bi)")
    parser.add_argument("-p", "--path", help="Draw path from the Source to the Target", action="store_true")
    args = parser.parse_args()

    if not args.file:
        raise ValueError("Nie podano pliku")
    
    board = Board(args.file)

    if not args.algorithm:
        raise ValueError("Nie podano algorytmu")
    
    match(args.algorithm):
        case "A*":
            alg = A_star(board)
        case "Bi":
            alg = Bidirectional_search(board)
        case _:
            raise ValueError("Błędny typ algorytmu")
        
    alg.solve()
    if args.path:
        alg.print_path()
    alg.statistics()

if __name__ == "__main__":
    main()