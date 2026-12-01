const assert = require('node:assert/strict');
const { spawnSync } = require('node:child_process');
const { existsSync } = require('node:fs');
const { basename, join } = require('node:path');
const { performance } = require('node:perf_hooks');

const windows = process.platform === 'win32';
const pythonName = windows ? 'python.exe' : 'python3';
const localPython = join(__dirname, '.venv', windows ? 'Scripts' : 'bin', pythonName);
const python = !process.env.VIRTUAL_ENV && existsSync(localPython) ? localPython : pythonName;

function callAocd(...args) {
    const result = spawnSync(python, ['-X', 'utf8', join(__dirname, 'run_util.py'), ...args], {
        encoding: 'utf8',
        stdio: ['inherit', args.length === 1 ? 'pipe' : 'inherit', 'inherit'],
    });
    if (result.error) throw result.error;
    if (result.status !== 0) {
        throw new Error(`Advent of Code client exited with ${result.signal ?? result.status}`);
    }
    return result.stdout;
}

function runPart(day, description, solve, data) {
    const start = performance.now();
    const result = solve(data);
    console.log(`day ${day} - ${description} -> result [${result}], duration ${performance.now() - start} ms`);
    return result;
}

function runPuzzle(filename, partA, partB, examples) {
    const match = /^day_(\d{2})\.js$/.exec(basename(filename));
    assert(match, 'Name your solution day_XX.js, for example day_01.js');
    const day = Number(match[1]);
    const data = callAocd(day);
    const start = performance.now();

    for (const [part, solve, exampleIndex] of [['a', partA, 1], ['b', partB, 2]]) {
        if (solve == null) continue;

        for (const example of examples) {
            const expected = example[exampleIndex];
            if (expected == null) continue;

            const actual = runPart(day, `example part_${part}`, solve, example[0]);
            assert.equal(actual, expected, `Example did not match for part_${part}: ${actual} != ${expected}`);
        }

        const answer = runPart(day, `puzzle part_${part}`, solve, data);
        assert(typeof answer === 'string' || typeof answer === 'bigint' || Number.isFinite(answer),
            `Part ${part} must return a string, number, or BigInt`);
        callAocd(day, part, String(answer));
    }

    console.log(`total duration: ${performance.now() - start} ms`);
}

module.exports = { runPuzzle };
