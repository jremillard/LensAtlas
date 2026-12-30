# Zoom lens, 15 elements, 81.01 to 194.46 mm, f/4

- lens: US4094586A/example-3
- source: US4094586A
- example: Example 3 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 81.01 to 194.46
- f_number: 4
- wavelength_um: 0.5876
- reading: AI

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 15 elements with
spherical surfaces only. The focal length is 81.01 to 194.46 mm at f/4. The table gives 3 positions.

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

| position | focal length | d5 | d10 | d13 | d26 |
|---|---|---|---|---|---|
| 1 | 81.01 | 3.923 | 37.211 | 12 | 44.83121 |
| 2 | 126.01 | 26.143 | 22.925 | 4.065 | 44.83193 |
| 3 | 194.46 | 40.223 | 1.196 | 11.714 | 44.83086 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 302.521 | 3 | 1.80518 / 25.4 | element 1 |
| 2 | 99.734 | 6.034 | 1.58913 / 61.1 | element 2 |
| 3 | -276.288 | 0.1 | air |  |
| 4 | 87.859 | 4.89 | 1.58913 / 61.1 | element 3 |
| 5 | 1521.034 | d5 | air |  |
| 6 | -249.143 | 1.6 | 1.713 / 53.9 | element 4 |
| 7 | 58.335 | 2.97 | air |  |
| 8 | -75.382 | 1.6 | 1.713 / 53.9 | element 5 |
| 9 | 40.008 | 4.19 | 1.80518 / 25.4 | element 6 |
| 10 | 370.374 | d10 | air |  |
| 11 | 104.198 | 1.6 | 1.64769 / 33.8 | element 7 |
| 12 | 36.579 | 6.44 | 1.58913 / 61.1 | element 8 |
| 13 | -129.164 | d13 | air |  |
| 14 | 36.673 | 6.94 | 1.51633 / 64.1 | element 9 |
| 15 | 188.364 | 0.6 | air |  |
| 16 | 54.993 | 1.46 | 1.64769 / 33.8 | element 10 |
| 17 | 31.252 | 3.85 | 1.54739 / 53.6 | element 11 |
| 18 | 144.658 | 8.71 | air |  |
| 19 | -158.414 | 2.39 | 1.8061 / 40.9 | element 12 |
| 20 | 114.916 | 33.17 | air |  |
| 21 | 388.587 | 2.42 | 1.60729 / 49.3 | element 13 |
| 22 | -95.805 | 4.48 | air |  |
| 23 | -24.88 | 1.32 | 1.6228 / 57 | element 14 |
| 24 | -60.604 | 0.3 | air |  |
| 25 | 49.996 | 2.95 | 1.54739 / 53.6 | element 15 |
| 26 | 126.851 | d26 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 81.01 | mm | 0.324 | printed | Example 3 in text.md |
| f_2 | focal length | position 2 | 126.01 | mm | 0.504 | printed | Example 3 in text.md |
| f_3 | focal length | position 3 | 194.46 | mm | 0.778 | printed | Example 3 in text.md |
| f_a | focal length of the fourth group | surfaces 14 to 20 | 129.81 | mm | 0.3 | printed | text.md, below the table: F4 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Radius r10 is printed as "370,374". Used: 370.374.
- The table was read by an AI from the text of the patent and traced before it was taken.
