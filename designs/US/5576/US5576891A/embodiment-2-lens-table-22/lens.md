# Zoom lens, 7 elements, 39.157 to 101.993 mm, f/4.6

- lens: US5576891A/embodiment-2-lens-table-22
- source: US5576891A
- example: Embodiment 2 lens table 22, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 39.157 to 101.993
- f_number: 4.6
- half_field_deg: 28.4 to 12
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Ricoh Company, Ltd. from the patent "Zoom lens using a first lens group having a
positive focal length and a second lens group having a negative focal length". It has 7 elements and
2 aspheric surfaces. The focal length is 39.157 to 101.993 mm at f/4.6, with a half field of 28.4 to
12 degrees. The table gives 3 positions.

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
| 1 | 39.157 | 4.6 | 28.4 | 16.12 | 7.019978 |
| 2 | 63.199 | not given | not given | 7.71 | 31.101333 |
| 3 | 101.993 | not given | 12 | 2.5 | 69.95994 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 17.492 | 2.12 | 1.56732 / 42.84 | element 1 |
| 2 | 41.791 | 1.53 | air |  |
| 3 | -15.702 | 1.5 | 1.835 / 42.98 | element 2 |
| 4 | 17.199 | 0.1 | air |  |
| 5 | 15.851 | 4.57 | 1.58913 / 61.25 | element 3 |
| 6 | -16.093 | 0.73 | air |  |
| 7 | 67.454 | 3.69 | 1.58313 / 59.46 | element 4 |
| 8 | -23.919 | 0.5 | air | asphere |
| 9 | infinity | d9 | air | stop |
| 10 | -66.431 | 3.02 | 1.70154 / 41.15 | element 5 |
| 11 | -21.513 | 3.04 | air | asphere |
| 12 | -14.6 | 1.5 | 1.7433 / 49.22 | element 6 |
| 13 | -412.592 | 2.74 | air |  |
| 14 | -22.662 | 1.8 | 1.48749 / 70.44 | element 7 |
| 15 | -43.322 | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 8 | -0.7489 | 1.00234E-05 | 1.08585E-08 | 1.88892E-09 | 7.66249E-11 |
| 11 | 0.46689 | -8.07997E-06 | -2.81752E-08 | -3.12182E-10 | -9.78419E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 39.157 | mm | 0.157 | printed | lens table of Embodiment 2 lens table 22 in text.md |
| f_2 | focal length | position 2 | 63.199 | mm | 0.253 | printed | lens table of Embodiment 2 lens table 22 in text.md |
| f_3 | focal length | position 3 | 101.993 | mm | 0.408 | printed | lens table of Embodiment 2 lens table 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
