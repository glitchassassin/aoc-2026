import { readFileSync } from "fs"

/**
 * Returns the `example.txt` input for a given day as a string
 * 
 * @param {string} day: the subfolder (e.g. `day-1`)
 */
export function example(day) {
    const buffer = readFileSync(`${day}/example.txt`)
    return buffer.toString();
}

/**
 * Returns the `puzzle-input.txt` input for a given day as a string
 * 
 * @param {string} day: the subfolder (e.g. `day-1`)
 */
export function puzzleInput(day) {
    const buffer = readFileSync(`${day}/puzzle-input.txt`)
    return buffer.toString();
}

/**
 * Treats the input as an array of strings
 * 
 * @param {string} contents: a string of newline-delimited records
 */
export function lines(contents) {
    return contents.split("\n");
}