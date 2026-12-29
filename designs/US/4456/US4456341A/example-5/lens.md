# Camera lens, 13 elements, 71 mm, f/4

- lens: US4456341A/example-5
- source: US4456341A
- example: Example 5, in text.md
- type: camera lens
- elements: 13
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 71
- f_number: 4
- half_field_deg: 17.2
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Canon Kabushiki Kaisha from the patent "Zoom objective". It has 13 elements with
spherical surfaces only. The focal length is 71 mm at f/4, with a half field of 17.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 17.2 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 134.51 | 3.5 | 1.53113 / 62.4 | element 1 |
| 2 | -1799.77 | 0.15 | air |  |
| 3 | 88.29 | 2.4 | 1.80518 / 25.4 | element 2 |
| 4 | 52.93 | 6.5 | 1.618 / 63.4 | element 3 |
| 5 | 917.45 | 1.65 | air |  |
| 6 | 364.88 | 4.2 | 1.80518 / 25.4 | element 4 |
| 7 | -49.6 | 1.5 | 1.6425 / 58.4 | element 5 |
| 8 | 42.1 | 3.16 | air |  |
| 9 | -42.38 | 1.5 | 1.713 / 53.8 | element 6 |
| 10 | 760.43 | 26.47 | air |  |
| 11 | 205.76 | 5.1 | 1.54771 / 62.9 | element 7 |
| 12 | -32.28 | 1.5 | 1.80518 / 25.4 | element 8 |
| 13 | -50.7 | 11.27 | air |  |
| 14 | 30.19 | 3.3 | 1.54771 / 62.9 | element 9 |
| 15 | 73.78 | 0.15 | air |  |
| 16 | 34.08 | 2.4 | 1.51633 / 64.1 | element 10 |
| 17 | 78.31 | 4.23 | air |  |
| 18 | 423.61 | 1.94 | 1.80518 / 25.4 | element 11 |
| 19 | 78.97 | 33.58 | air |  |
| 20 | -16.59 | 1.6 | 1.6134 / 43.8 | element 12 |
| 21 | -30.56 | 0.15 | air |  |
| 22 | 91 | 3.3 | 1.6727 / 32.1 | element 13 |
| 23 | -127.25 | 37.704551 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 71 | mm | 0.284 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The space after surface 5, 10, 13 of the patent is variable. The lens is given at one setting
  only, the first that the patent prints.
