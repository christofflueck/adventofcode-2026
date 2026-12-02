from run_util import run_puzzle


def parse_data(data: str):
    return [int(x) for x in data.split('\n')]

ORDER = 'roygbv'

LOOKUP = dict()
for i,waypoint in enumerate(ORDER):
    LOOKUP[waypoint] = i

MAX_INSTRUCTION = len(ORDER)

def part_a(data: str) -> int:
    position = 0
    pos_index = 0
        
    
    for instruction in data:
        pos_next = LOOKUP[instruction]
        
        if pos_next > pos_index:
            position += pos_next - pos_index
        else:
            position += pos_next - pos_index + MAX_INSTRUCTION
        pos_index = pos_next

    return position

MAX_VALUE = 'rvbgyo'
LOOKUP_MAX_VALUE = dict()
for i,waypoint in enumerate(MAX_VALUE):
    LOOKUP_MAX_VALUE[waypoint] = i

def part_b(data: str) -> int:
    return part_a(sorted(data, key= lambda instruction: LOOKUP_MAX_VALUE[instruction]))


def main():
    examples = [
        ("""obbvb""", 16, None),
        ("""roygbv""", 11, None),
        ("""vbgyor""", 30, None),
        ("""vvvvvv""", 35, None),
        ("""rybryb""", None, 32),
        ("""vrvbvg""", None, 33),
        ("""roygbvroygbvroygbv""", None, 103),
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()
