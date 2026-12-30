# Zoom lens, 15 elements, 28.799 to 132 mm

- lens: US4523814A/example-3
- source: US4523814A
- example: Example 3, in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere
- materials: model glass
- configurations: 4
- object: infinity
- focal_length_mm: 28.799 to 132
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Asahi Kogaku Kogyo Kabushiki Kaisha from the patent "Zoom lens". It has 15 elements
with spherical surfaces only. The focal length is 28.799 to 132 mm. The table gives 4 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d13 | d17 | d28 |
|---|---|---|---|---|---|---|---|
| 1 | 28.799 | not given | not given | 0.804 | 15.195 | 16.603 | 39.084823 |
| 2 | 50 | not given | not given | 15.06 | 8.75 | 10.798 | 51.401073 |
| 3 | 103 | not given | not given | 28.638 | 2.795 | 3.736 | 73.830107 |
| 4 | 132 | not given | not given | 43.895 | 1.999 | 0.8 | 55.920405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 442.23 | 2 | 1.84666 / 23.9 | element 1 |
| 2 | 64.265 | 0.66 | air |  |
| 3 | 67.343 | 8.8 | 1.883 / 40.8 | element 2 |
| 4 | 2219.557 | 0.15 | air |  |
| 5 | 62.922 | 6.3 | 1.816 / 46.6 | element 3 |
| 6 | 215.088 | d6 | air |  |
| 7 | 79.83 | 1.6 | 1.883 / 40.8 | element 4 |
| 8 | 17.527 | 5.96 | air |  |
| 9 | -132.071 | 2 | 1.83481 / 42.7 | element 5 |
| 10 | 35.927 | 0.1 | air |  |
| 11 | 25.661 | 7.41 | 1.71736 / 29.5 | element 6 |
| 12 | -17.565 | 1.5 | 1.83481 / 42.7 | element 7 |
| 13 | 134.848 | d13 | air |  |
| 14 | 29.523 | 1.5 | 1.84666 / 23.9 | element 8 |
| 15 | 27.524 | 2 | air |  |
| 16 | 47.276 | 2.23 | 1.83481 / 42.7 | element 9 |
| 17 | 464.51 | d17 | air |  |
| 18 | 25.241 | 7.44 | 1.72916 / 54.7 | element 10 |
| 19 | -59.424 | 1.6 | air |  |
| 20 | -31.754 | 8.43 | 1.84666 / 23.9 | element 11 |
| 21 | -14.981 | 1.3 | 1.7618 / 27.1 | element 12 |
| 22 | 39.641 | 2.2 | air |  |
| 23 | -181.678 | 3.23 | 1.83481 / 42.7 | element 13 |
| 24 | -39.108 | 0.2 | air |  |
| 25 | 47.277 | 10.06 | 1.48749 / 70.1 | element 14 |
| 26 | -23.66 | 1 | air |  |
| 27 | -18.441 | 1.6 | 1.883 / 40.8 | element 15 |
| 28 | -54.267 | d28 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 28.799 | mm | 0.115 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 103 | mm | 0.412 | printed | lens table of Example 3 in text.md |
| f_4 | focal length | position 4 | 132 | mm | 0.528 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- The patent prints no focal length for position 2 and 3.
