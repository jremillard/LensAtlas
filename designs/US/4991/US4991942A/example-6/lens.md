# Zoom lens, 10 elements, 7.64 to 25.76 mm, f/2.5 to 3.3

- lens: US4991942A/example-6
- source: US4991942A
- example: Example 6, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 7.64 to 25.76
- f_number: 2.5 to 3.3
- half_field_deg: 27.65 to 8.86
- wavelength_um: 0.5461
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens". It has 10 elements with spherical
surfaces only. The focal length is 7.64 to 25.76 mm at f/2.5 to 3.3, with a half field of 27.65 to
8.86 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the e line (546.1 nm).

## System

- Object at infinity.
- Stop: surface 12.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d11 | d12 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 7.64 | 2.5 | 27.65 | 1.41 | 13.55 | 5.36 | 2.4 | 1.154481 |
| 2 | 16.61 | not given | not given | 9.31 | 5.65 | 2.9 | 4.86 | 1.152939 |
| 3 | 25.76 | 3.3 | 8.855 | 12.7 | 2.26 | 1.2 | 6.56 | 1.156069 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 89.644 | 1.3 | 1.80518 / 25.4 | element 1 |
| 2 | 30.333 | 4 | 1.51633 / 64.1 | element 2 |
| 3 | -261.567 | 0.15 | air |  |
| 4 | 21.809 | 2.9 | 1.6968 / 55.5 | element 3 |
| 5 | 94.496 | d5 | air |  |
| 6 | -151.325 | 1 | 1.7725 / 49.6 | element 4 |
| 7 | 8.57 | 1.73 | air |  |
| 8 | 38.912 | 0.8 | 1.7725 / 49.6 | element 5 |
| 9 | 11.546 | 1.27 | air |  |
| 10 | 11.5 | 1.8 | 1.84666 / 23.9 | element 6 |
| 11 | 25.824 | d11 | air |  |
| 12 | infinity | d12 | air | stop |
| 13 | -345.031 | 2.5 | 1.56732 / 42.8 | element 7 |
| 14 | -15.534 | 0.15 | air |  |
| 15 | 8.461 | 2.5 | 1.7725 / 49.6 | element 8 |
| 16 | -74.804 | 1.5 | air |  |
| 17 | -18.059 | 4.8 | 1.84666 / 23.9 | element 9 |
| 18 | 6.373 | 0.78 | air |  |
| 19 | 12.287 | 2.4 | 1.62299 / 58.1 | element 10 |
| 20 | -14.989 | d20 | air |  |
| 21 | infinity | 6.45 | 1.51633 / 64.1 |  |
| 22 | infinity | d22 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 7.64 | mm | 0.0306 | printed | lens table of Example 6 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1.15 | mm | 0.006 | printed | lens table of Example 6 in text.md |
| f_2 | focal length | position 2 | 16.61 | mm | 0.0664 | printed | lens table of Example 6 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1.15 | mm | 0.0083 | printed | lens table of Example 6 in text.md |
| f_3 | focal length | position 3 | 25.76 | mm | 0.103 | printed | lens table of Example 6 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1.15 | mm | 0.0129 | printed | lens table of Example 6 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
