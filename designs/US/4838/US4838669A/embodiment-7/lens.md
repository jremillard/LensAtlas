# Zoom lens, 7 elements, 35 to 70 mm, f/4.5 to 5.6

- lens: US4838669A/embodiment-7
- source: US4838669A
- example: Embodiment 7, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 35 to 70
- f_number: 4.5 to 5.6
- half_field_deg: 31.7
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Optical Co., Ltd. from the patent "Compact zoom lens system". It has 7
elements and one aspheric surface. The focal length is 35 to 70 mm at f/4.5 to 5.6, with a half
field of 31.7 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- F-number: not given in the lens table for every position. No expected value depends on it. Use F/4
  for drawings.
- Field: not given in the lens table for every position.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d15 |
|---|---|---|---|---|---|
| 1 | 35 | 4.5 | 31.7 | 12.607 | 5.930192 |
| 2 | 50 | not given | not given | 5.612 | 21.96588 |
| 3 | 70 | 5.6 | not given | 0.949 | 43.345656 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.248 | 2.5 | 1.72825 / 28.46 | element 1 |
| 2 | 32.194 | 2.2 | air |  |
| 3 | -16.21 | 1.2 | 1.80518 / 25.43 | element 2 |
| 4 | -213.796 | 1.56 | air |  |
| 5 | -36.513 | 2.69 | 1.5927 / 35.29 | element 3 |
| 6 | -20.816 | 0.15 | air |  |
| 7 | 31.396 | 3.31 | 1.56873 / 63.16 | element 4 |
| 8 | -19.463 | 1.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | 1585.057 | 3.94 | 1.54814 / 45.78 | element 5 |
| 11 | -19.148 | 0.15 | air |  |
| 12 | -29.681 | 1.18 | 1.72 / 50.25 | element 6 |
| 13 | 99.779 | 5.95 | air |  |
| 14 | -12.743 | 1.75 | 1.72916 / 54.68 | element 7 |
| 15 | -29.884 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 |
|---|---|---|
| 8 | -2.8287 | -1.9498E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 35 | mm | 0.14 | printed | lens table of Embodiment 7 in text.md |
| f_2 | focal length | position 2 | 50 | mm | 0.2 | printed | lens table of Embodiment 7 in text.md |
| f_3 | focal length | position 3 | 70 | mm | 0.28 | printed | lens table of Embodiment 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
