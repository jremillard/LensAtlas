# Zoom lens, 14 elements, 81 to 194.44 mm, f/4

- lens: US4094586A/example-2
- source: US4094586A
- example: Example 2 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81 to 194.44
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 14 elements with
spherical surfaces only. The focal length is 81 to 194.44 mm at f/4. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | d5 | d10 | d13 | d25 |
|---|---|---|---|---|---|
| 1 | 81 | 3.54 | 37.346 | 12 | 45.61221 |
| 2 | 126 | 25.76 | 23.061 | 4.065 | 45.61234 |
| 3 | 194.44 | 39.84 | 1.332 | 11.713 | 45.61281 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 299.582 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 99.34 | 6.4 | 1.58913 / 61.1 | element 2 |
| 3 | -223.035 | 0.1 | air |  |
| 4 | 85.752 | 4.89 | 1.58913 / 61.1 | element 3 |
| 5 | 535.718 | d5 | air |  |
| 6 | -303.748 | 1.6 | 1.713 / 53.9 | element 4 |
| 7 | 58.079 | 2.97 | air |  |
| 8 | -74.086 | 1.6 | 1.713 / 53.9 | element 5 |
| 9 | 39.082 | 4.19 | 1.80518 / 25.4 | element 6 |
| 10 | 321.421 | d10 | air |  |
| 11 | 102.994 | 1.6 | 1.64769 / 33.8 | element 7 |
| 12 | 35.328 | 6.44 | 1.58913 / 61.1 | element 8 |
| 13 | -129.625 | d13 | air |  |
| 14 | 38.933 | 4.44 | 1.51633 / 64.1 | element 9 |
| 15 | 196.503 | 0.2 | air |  |
| 16 | 50.668 | 2.52 | 1.51633 / 64.1 | element 10 |
| 17 | 88.204 | 9.11 | air |  |
| 18 | -649.191 | 9.79 | 1.74 / 28.3 | element 11 |
| 19 | 87.775 | 30.01 | air |  |
| 20 | 150.725 | 3.36 | 1.60729 / 49.3 | element 12 |
| 21 | -65.259 | 3.59 | air |  |
| 22 | -26.416 | 1.5 | 1.6935 / 53.3 | element 13 |
| 23 | 223.506 | 0.1 | air |  |
| 24 | 62.316 | 3.97 | 1.60729 / 49.3 | element 14 |
| 25 | -144.433 | d25 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81 | mm | 0.324 | printed | Example 2 in text.md |
| f_2 | focal length | position 2 | 126 | mm | 0.504 | printed | Example 2 in text.md |
| f_3 | focal length | position 3 | 194.44 | mm | 0.778 | printed | Example 2 in text.md |
| f_a | focal length of the fourth group | surfaces 14 to 19 | 121.47 | mm | 0.3 | printed | text.md, below the table: F4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
