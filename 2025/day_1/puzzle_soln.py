from rich import print


def read_puzzle(puzzle_path):
    lines = [x.strip() for x in open(puzzle_path).readlines()]
    return lines


def main(puzzle_path):
    lines = read_puzzle(puzzle_path=puzzle_path)
    print(lines)


if __name__ == '__main__':
    main(puzzle_path='../data/day_1_sample.txt')
    # main(puzzle_path='../data/day_1_data.txt')
