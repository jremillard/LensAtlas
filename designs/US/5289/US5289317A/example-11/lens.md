# Zoom lens, 10 elements, 36.2 to 101.51 mm, f/2.9 to 6.6

- lens: US5289317A/example-11
- source: US5289317A
- example: Example 11, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 36.2 to 101.51
- f_number: 2.9 to 6.6
- half_field_deg: 30.85 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Compact zoom lens". It has 10 elements with
spherical surfaces only. The focal length is 36.2 to 101.51 mm at f/2.9 to 6.6, with a half field of
30.85 to 12 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 10.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d4 | d14 | d20 |
|---|---|---|---|---|---|---|
| 1 | 36.2 | 2.9 | 30.85 | 18.32 | 11.65 | 11.275523 |
| 2 | 63.81 | not given | not given | 8.68 | 3.51 | 35.308688 |
| 3 | 101.51 | 6.6 | 12 | 0.97 | 0.47 | 62.275301 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -65.2 | 1.7 | 1.7725 / 49.6 | element 1 |
| 2 | 28.29 | 2.56 | air |  |
| 3 | 33.11 | 4.27 | 1.72825 / 28.5 | element 2 |
| 4 | 946.73 | d4 | air |  |
| 5 | 50.03 | 2.8 | 1.51633 / 64.1 | element 3 |
| 6 | -80.62 | 0.2 | air |  |
| 7 | 29.19 | 4.84 | 1.57135 / 53 | element 4 |
| 8 | -25.51 | 2.1 | 1.84666 / 23.9 | element 5 |
| 9 | 394.09 | 1.28 | air |  |
| 10 | infinity | 5.7 | air | stop |
| 11 | 59.07 | 1.18 | 1.834 / 37.2 | element 6 |
| 12 | 26.22 | 1.56 | air |  |
| 13 | 52.16 | 3.02 | 1.69895 / 30.1 | element 7 |
| 14 | -41.07 | d14 | air |  |
| 15 | 112.67 | 3.83 | 1.58144 / 40.8 | element 8 |
| 16 | -36.04 | 4.74 | air |  |
| 17 | -24.03 | 1.2 | 1.834 / 37.2 | element 9 |
| 18 | 370.96 | 1.51 | air |  |
| 19 | -61.76 | 1.5 | 1.62299 / 58.1 | element 10 |
| 20 | 114.89 | d20 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 36.2 | mm | 0.145 | printed | lens table of Example 11 in text.md |
| f_2 | focal length | position 2 | 63.81 | mm | 0.255 | printed | lens table of Example 11 in text.md |
| f_3 | focal length | position 3 | 101.51 | mm | 0.406 | printed | lens table of Example 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
