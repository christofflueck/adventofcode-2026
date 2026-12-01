# Advent of Code 2026

Copy the template for the language you want to use and name it for the puzzle day.

| Language | Template | Run Day 1 |
| --- | --- | --- |
| Python | `template.py` | `python day_01.py` |
| JavaScript | `template.js` | `node day_01.js` |

Both runners use the same `advent-of-code-data` installation (`pip install -r requirements.txt`), session (`AOC_SESSION` or your existing `aocd` configuration), and input cache. JavaScript requires Node.js and uses the active Python virtual environment or the repo’s `.venv` if present. It needs no npm packages.

In JavaScript, each example is `[input, expectedA, expectedB]`. Use `null` for an expected result you want to skip, or pass `null` in place of a solver to skip that part entirely. Each part checks its examples, times the solution on your puzzle input, and submits the answer automatically.
