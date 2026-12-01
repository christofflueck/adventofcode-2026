from collections import Counter, defaultdict
import math

from run_util import run_puzzle


def parse_data(data: str):
    return [int(x) for x in data.split('\n')]


def part_a(data: str) -> int:
    lookup = Counter(data.split('\n'))    
    return math.prod([int(x) for x, _ in lookup.most_common(3)])


def part_b(data: str) -> int:
    lookup = Counter(data.split('\n'))    
    return math.prod([int(x) for x, _ in lookup.most_common()[-3:]])


def main():
    examples = [
        ("""57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76""", 186276, 193050)
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()