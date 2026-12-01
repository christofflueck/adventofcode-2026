const { runPuzzle } = require('./run_util');



function partA(data) {
    const rows = data.split('\n');
    const lookup = new Map();
    for (const num of rows) {
        if (lookup.has(num)) {
            lookup.set(num, lookup.get(num) + 1)
        } else {
            lookup.set(num, 1)
        }
    }
    const sorted = [...lookup.entries()].toSorted((a,b) => a[1] - b[1])
    return sorted.slice(-3).reduce((r, item) => r = r * item[0], 1);
}

function partB(data) {
    const rows = data.split('\n');
    const lookup = new Map();
    for (const num of rows) {
        if (lookup.has(num)) {
            lookup.set(num, lookup.get(num) + 1)
        } else {
            lookup.set(num, 1)
        }
    }
    const sorted = [...lookup.entries()].toSorted((a,b) => a[1] - b[1])
    return sorted.slice(0,3).reduce((r, item) => r = r * item[0], 1);
}

if (require.main === module) {
    const examples = [
        [`57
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
76`, 186276, 193050],
    ];
    runPuzzle(__filename, partA, partB, examples);
}

module.exports = { partA, partB };
