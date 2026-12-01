import { example, lines, puzzleInput } from "../lib/files.mjs";

function solution(input) {
    return Object.entries(
        lines(input)
            .reduce((counters, id) => {
                // Count the IDs
                counters[id] = (counters[id] ?? 0) + 1
                return counters;
            }, {})
    )
    .toSorted((a, b) => a[1] - b[1])
    .slice(0, 3)
    .map(i => Number(i[0]))
    .reduce((total, i) => total * i)
}

console.log("Example: ", solution(example('day-1')))
console.log("Solution: ", solution(puzzleInput('day-1')))