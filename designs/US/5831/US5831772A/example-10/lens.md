# Zoom lens, 10 elements, 39 to 104.46 mm, f/3.7 to 8.2

- lens: US5831772A/example-10
- source: US5831772A
- example: Example 10, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39 to 104.46
- f_number: 3.7 to 8.2
- half_field_deg: 29 to 11.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 39 to 104.46 mm at f/3.7 to 8.2, with a half field of
29 to 11.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d13 | d19 |
|---|---|---|---|---|---|---|
| 1 | 39 | 3.7 | 29 | 3 | 11.28 | 7.155609 |
| 2 | 65.28 | not given | not given | 6.75 | 5.13 | 26.509991 |
| 3 | 104.46 | 8.2 | 11.7 | 14.3 | 1.16 | 50.338593 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 66.15 | 1.5 | 1.84666 / 23.9 | element 1 |
| 2 | 38.83 | 0.5 | air |  |
| 3 | 25.03 | 2.5 | 1.48749 / 70.2 | element 2 |
| 4 | -284.26 | d4 | air |  |
| 5 | infinity | 2 | air | stop |
| 6 | -13.76 | 1 | 1.48749 / 70.2 | element 3 |
| 7 | 15.81 | 8.23 | 1.56138 / 45.2 | element 4 |
| 8 | -20.42 | 2.18 | air |  |
| 9 | -121.57 | 1.8 | 1.48749 / 70.2 | element 5 |
| 10 | -29.42 | 0.12 | air |  |
| 11 | 52.63 | 4 | 1.48749 / 70.2 | element 6 |
| 12 | -14.07 | 1.1 | 1.84666 / 23.9 | element 7 |
| 13 | -28 | d13 | air |  |
| 14 | -41.63 | 2.6 | 1.84666 / 23.8 | element 8 |
| 15 | -20.73 | 0.12 | air |  |
| 16 | -30.78 | 1.3 | 1.6968 / 55.5 | element 9 |
| 17 | 104.08 | 5.5 | air |  |
| 18 | -15.07 | 1.5 | 1.713 / 53.8 | element 10 |
| 19 | -58.23 | d19 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39 | mm | 0.156 | printed | lens table of Example 10 in text.md |
| f_2 | focal length | position 2 | 65.28 | mm | 0.261 | printed | lens table of Example 10 in text.md |
| f_3 | focal length | position 3 | 104.46 | mm | 0.418 | printed | lens table of Example 10 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
