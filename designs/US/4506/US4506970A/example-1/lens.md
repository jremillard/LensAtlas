# Zoom lens, 12 elements, 1 to 4.753 mm, f/1.8 to 2

- lens: US4506970A/example-1
- source: US4506970A
- example: Example 1, in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 1 to 4.753
- f_number: 1.8 to 2
- half_field_deg: 21 to 4.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Focus detection device". It has 12 elements
with spherical surfaces only. The focal length is 1 to 4.753 mm at f/1.8 to 2, with a half field of
21 to 4.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d23 |
|---|---|---|---|---|---|---|---|
| 1 | 1 | 1.8 | 21 | 0.125 | 1.489 | 0.55 | 1.623958 |
| 2 | 2.18 | not given | not given | 1.081 | 1.051 | 0.033 | 1.623392 |
| 3 | 4.753 | 2 | 4.6 | 1.519 | 0.096 | 0.55 | 1.622176 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 6.471 | 0.15 | 1.80518 / 25.4 | element 1 |
| 2 | 2.689 | 0.593 | 1.58913 / 61 | element 2 |
| 3 | -8.183 | 0.011 | air |  |
| 4 | 2.098 | 0.36 | 1.58913 / 61 | element 3 |
| 5 | 7.249 | d5 | air |  |
| 6 | 25.887 | 0.068 | 1.697 / 48.5 | element 4 |
| 7 | 0.863 | 0.216 | air |  |
| 8 | -1.191 | 0.068 | 1.6935 / 53.2 | element 5 |
| 9 | 1.012 | 0.3 | 1.80518 / 25.4 | element 6 |
| 10 | -13.014 | d10 | air |  |
| 11 | 2.949 | 0.39 | 1.62374 / 47.1 | element 7 |
| 12 | -1.374 | 0.068 | 1.80518 / 25.4 | element 8 |
| 13 | -3.288 | d13 | air |  |
| 14 | infinity | 0.563 | 1.51633 / 64.1 |  |
| 15 | infinity | 0.397 | air |  |
| 16 | 4.211 | 0.203 | 1.72342 / 38 | element 9 |
| 17 | -3.553 | 0.061 | air |  |
| 18 | -1.671 | 0.103 | 1.80518 / 25.4 | element 10 |
| 19 | -2.615 | 0.85 | air |  |
| 20 | 4.574 | 0.103 | 1.84666 / 23.9 | element 11 |
| 21 | 1.19 | 0.123 | air |  |
| 22 | 1.526 | 0.357 | 1.7725 / 49.6 | element 12 |
| 23 | -2.272 | d23 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 1 | mm | 0.051 | printed | lens table of Example 1 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.625 | mm | 0.0065 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 2.18 | mm | 0.00872 | printed | lens table of Example 1 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.625 | mm | 0.0065 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 4.753 | mm | 0.019 | printed | lens table of Example 1 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.625 | mm | 0.0065 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
