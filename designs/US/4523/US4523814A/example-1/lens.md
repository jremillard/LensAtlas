# Zoom lens, 16 elements, 28.806 to 132.342 mm

- lens: US4523814A/example-1
- source: US4523814A
- example: Example 1, in text.md
- type: zoom lens
- elements: 16
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.806 to 132.342
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 16 elements
with spherical surfaces only. The focal length is 28.806 to 132.342 mm. The table gives 4 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d31 |
|---|---|---|---|---|---|---|---|
| 1 | 28.806 | not given | not given | 1.2 | 18.58 | 17.82 | 37.419757 |
| 2 | 50.037 | not given | not given | 15.42 | 11.54 | 10.03 | 49.573678 |
| 3 | 103.062 | not given | not given | 34.47 | 5.36 | 2.54 | 63.238208 |
| 4 | 132.342 | not given | not given | 44.58 | 3.2 | 0.8 | 57.701081 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 505.7 | 2 | 1.80518 / 25.4 | element 1 |
| 2 | 69.12 | 1.88 | air |  |
| 3 | 71.4 | 9.84 | 1.72916 / 54.7 | element 2 |
| 4 | -444.818 | 0.15 | air |  |
| 5 | 66.3 | 5.69 | 1.883 / 40.8 | element 3 |
| 6 | 175.741 | d6 | air |  |
| 7 | 184.399 | 1.2 | 1.883 / 40.8 | element 4 |
| 8 | 18.24 | 5.7 | air |  |
| 9 | -119.28 | 1.3 | 1.816 / 46.6 | element 5 |
| 10 | 57.091 | 0.1 | air |  |
| 11 | 28.002 | 7.41 | 1.7552 / 27.5 | element 6 |
| 12 | -28.002 | 1.2 | 1.816 / 46.6 | element 7 |
| 13 | 75 | d13 | air |  |
| 14 | 26.47 | 2 | 1.7552 / 27.5 | element 8 |
| 15 | 22.339 | 2 | air |  |
| 16 | 33.299 | 3.3 | 1.7725 / 49.7 | element 9 |
| 17 | 154.4 | d17 | air |  |
| 18 | 31.12 | 4.5 | 1.618 / 63.4 | element 10 |
| 19 | -206.849 | 2.22 | air |  |
| 20 | -32.889 | 1.2 | 1.80518 / 25.4 | element 11 |
| 21 | -181.168 | 0.2 | air |  |
| 22 | 32.889 | 9.39 | 1.62041 / 60.3 | element 12 |
| 23 | -52.5 | 0.3 | air |  |
| 24 | 260 | 1.3 | 1.83481 / 42.7 | element 13 |
| 25 | 24.157 | 2.3 | air |  |
| 26 | 35.862 | 4.84 | 1.48749 / 70.1 | element 14 |
| 27 | -61.411 | 0.2 | air |  |
| 28 | 104.599 | 5.06 | 1.6668 / 33 | element 15 |
| 29 | -36.8 | 3.21 | air |  |
| 30 | -19.38 | 1.3 | 1.883 / 40.8 | element 16 |
| 31 | -88.2 | d31 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.806 | mm | 0.115 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 50.037 | mm | 0.2 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 103.062 | mm | 0.412 | printed | lens table of Example 1 in text.md |
| f_4 | focal length | position 4 | 132.342 | mm | 0.529 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints no focal length for position 2 and 3.
- The head of the table prints 28.805 for the shortest focal length, the table of positions 28.806.
