# Zoom lens, 12 elements, 103 to 290.28 mm

- lens: US5042927A/example-6
- source: US5042927A
- example: Example 6, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 103 to 290.28
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 12 elements with
spherical surfaces only. The focal length is 103 to 290.28 mm. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d9 | d13 | d16 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 103 | not given | not given | 3 | 24.08 | 0.59 | 28.86 | 41.015438 |
| 2 | 162.29 | not given | not given | 27.5 | 14.26 | 10.42 | 19.7 | 50.174515 |
| 3 | 290.28 | not given | not given | 53 | 3.62 | 21.06 | 1.19 | 68.63319 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 81.21 | 2.7 | 1.80518 / 25.4 | element 1 |
| 2 | 54.67 | 8.5 | 1.51633 / 64.1 | element 2 |
| 3 | -512.46 | 0.2 | air |  |
| 4 | 83 | 3.8 | 1.48749 / 70.2 | element 3 |
| 5 | 205 | d5 | air |  |
| 6 | -56.34 | 1.3 | 1.804 / 46.6 | element 4 |
| 7 | 32.37 | 2.9 | air |  |
| 8 | 41.26 | 3.6 | 1.72825 / 28.5 | element 5 |
| 9 | -159.98 | d9 | air |  |
| 10 | -1407.79 | 1.6 | 1.84666 / 23.9 | element 6 |
| 11 | 78.12 | 2.63 | air |  |
| 12 | 85.28 | 5.5 | 1.54739 / 53.5 | element 7 |
| 13 | -34.65 | d13 | air |  |
| 14 | 46.4 | 6.2 | 1.48749 / 70.2 | element 8 |
| 15 | -34.56 | 1.4 | 1.834 / 37.2 | element 9 |
| 16 | -77.43 | d16 | air |  |
| 17 | -2701.89 | 1 | 1.83481 / 42.7 | element 10 |
| 18 | 32.85 | 1.15 | air |  |
| 19 | -269.56 | 2.5 | 1.76182 / 26.5 | element 11 |
| 20 | -24.14 | 1 | 1.804 / 46.6 | element 12 |
| 21 | -800 | d21 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 103 | mm | 0.412 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 162.29 | mm | 0.649 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 290.28 | mm | 1.16 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
