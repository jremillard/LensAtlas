# Zoom lens, 10 elements, 82.8 to 193.13 mm

- lens: US5042927A/example-1
- source: US5042927A
- example: Example 1, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 82.8 to 193.13
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 82.8 to 193.13 mm. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given in the text. Use surface 1. No expected value depends on it.
- F-number: not given in the text. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the text.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d7 | d10 | d14 | d17 |
|---|---|---|---|---|---|---|---|---|
| 1 | 82.8 | not given | not given | 2.04 | 26.46 | 0.5 | 18.86 | 40.020839 |
| 2 | 134.58 | not given | not given | 30.72 | 15.97 | 9.95 | 10.12 | 45.490609 |
| 3 | 193.13 | not given | not given | 41.91 | 9.45 | 15.36 | 1.79 | 61.353774 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 53.18 | 1.8 | 1.80518 / 25.4 | element 1 |
| 2 | 38.56 | 0.46 | air |  |
| 3 | 41.07 | 5 | 1.60311 / 60.7 | element 2 |
| 4 | -652.73 | d4 | air |  |
| 5 | -45.4 | 1.2 | 1.7859 / 44.2 | element 3 |
| 6 | 40.44 | 2.5 | 1.80518 / 25.4 | element 4 |
| 7 | -742.47 | d7 | air |  |
| 8 | -323.47 | 1.21 | 1.84666 / 23.9 | element 5 |
| 9 | 76.33 | 4.2 | 1.51633 / 64.1 | element 6 |
| 10 | -28.78 | d10 | air |  |
| 11 | 30.62 | 3.6 | 1.53172 / 48.9 | element 7 |
| 12 | -90.86 | 0.67 | air |  |
| 13 | -47.34 | 1.2 | 1.80518 / 25.4 | element 8 |
| 14 | -80.98 | d14 | air |  |
| 15 | -89.47 | 2.8 | 1.84666 / 23.9 | element 9 |
| 16 | -20.36 | 1.2 | 1.8061 / 40.9 | element 10 |
| 17 | 40.052 | d17 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 82.8 | mm | 0.331 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 134.58 | mm | 0.538 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 193.13 | mm | 0.773 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
