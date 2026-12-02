const { runPuzzle } = require('./run_util');


const LOOKUP = {
    r: 0,
    o: 1,
    y: 2,
    g: 3,
    b: 4,
    v: 5
}

const MAX_INSTRUCTION = 6
function partA(data) {

    let position = 0
    let pos_index = 0

    for (let instruction of data) {
        let pos_next = LOOKUP[instruction]
        
        if (pos_next > pos_index) position += pos_next - pos_index
        else position += pos_next - pos_index + MAX_INSTRUCTION

        pos_index = pos_next
    }
    return position
}

const MAX_LOOKUP = {
    r: 0,
    v: 1,
    b: 2,
    g: 3,
    y: 4,
    o: 5,
}
function partB(data) {
    return partA(data.split('').sort((a,b) => MAX_LOOKUP[a] - MAX_LOOKUP[b]).join(''))
}

if (require.main === module) {
    const examples = [
        ["obbvb", 16, null],
        ["roygbv", 11, null],
        ["vbgyor", 30, null],
        ["vvvvvv", 35, null],
        ["rybryb", null, 32],
        ["vrvbvg", null, 33],
        ["roygbvroygbvroygbv", null, 103],
    ];
    runPuzzle(__filename, partA, partB, examples);
}

module.exports = { partA, partB };
