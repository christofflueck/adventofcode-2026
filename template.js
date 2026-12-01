const { runPuzzle } = require('./run_util');

function partA(data) {
    throw new Error('Implement part A');
}

function partB(data) {
    throw new Error('Implement part B');
}

if (require.main === module) {
    const examples = [
        [``, 1, 1],
    ];
    runPuzzle(__filename, partA, partB, examples);
}

module.exports = { partA, partB };
