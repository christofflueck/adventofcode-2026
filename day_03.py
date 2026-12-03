from run_util import run_puzzle


def parse_data(data: str):
    trees = set()
    max_y = 0
    max_x = 0
    for y, line in enumerate(data.split('\n')):
        for x, char in enumerate(line):
            if char == '#':
                trees.add((x,y))
                max_x = max(max_x, x)
                max_y = max(max_y, y)
    return trees, max_x, max_y


def part_a(data: str) -> int:
    trees, max_x, max_y = parse_data(data)
    squares = 0
    
    for tree_x, tree_y in trees:
        for diff in range(1, min(max_x - tree_x, max_y - tree_y) + 1):
            if (tree_x + diff, tree_y) in trees and (tree_x, tree_y + diff) in trees and (tree_x + diff, tree_y + diff) in trees:
                squares += 1
    
    
    return squares


def part_b(data: str) -> int:
    trees, max_x, max_y = parse_data(data)
    squares = 0
    
    for tree_x, tree_y in trees:
        for diff in range(1, min(max_x, max_y) + 1):
            for diff_1 in range (0, diff):
                diff_2 = diff - diff_1
                
                # top right
                if (tree_x + diff_1, tree_y + diff_2) not in trees:
                    continue
            
                # bottom left
                if (tree_x - diff_2, tree_y + diff_1) not in trees:
                    continue
            
                # bottom right
                if (tree_x - diff_2 + diff_1, tree_y + diff_2 + diff_1) not in trees:
                    continue
                squares += 1
    
    
    return squares


def main():
    examples = [
        ("""#...#
.....
.....
.....
#...#""", 1, 1),
        (""".#..#
.....
.....
.#..#
.....""", 1, 1),
        (""".....
.....
.##..
.##..
.....""", 1, 1),
        ("""#.###
.##.#
##.##
.#.#.
.##.#""", 1, None),
        ("""#..#
.##.
.##.
#..#""", 2, None),
        ("""#...#
.....
..#.#
.....
#.#.#""", 2, None),
        ("""#...#..
.......
..#...#
.......
#...#..
.......
..#...#""", 2, None),
        (""".##..
.##.#
.....
#.##.
..##.""", 2, None),
        ("""#.#.#
.....
#.#.#
.....
#.#.#""", 5, None),
        ("""#####
#####
#####
#####
#####""", 30, None),
        
        (""".#...
....#
.....
#....
...#.""", None, 1),
        ("""..#..
.....
#...#
.....
..#..""", None, 1),
        ("""....#..
.......
#......
.......
......#
.......
..#....""", None, 1),
        ("""#..#..#
.......
.......
#..#..#
.......
.......
#..#..#""", None, 6),
        ("""..#....
....#..
.#....#
...#...
#....#.
..#....
....#..""", None, 6),
        ("""#.###
.##.#
##.##
.#.#.
.##.#""", None, 5),
        ("""#######
#######
#######
#######
#######
#######
#######""", None, 196),
    ]
    day = int(__file__.split('/')[-1].split('.')[0][-2:])
    run_puzzle(day, part_a, part_b, examples)


if __name__ == '__main__':
    main()
