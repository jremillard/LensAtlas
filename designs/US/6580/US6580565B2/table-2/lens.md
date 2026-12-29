# Zoom lens, 10 elements, 8.1 to 28.76 mm, f/2.4 to 4.3

- lens: US6580565B2/table-2
- source: US6580565B2
- example: Table 2, in text.md
- type: zoom lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 8.1 to 28.76
- f_number: 2.4 to 4.3
- half_field_deg: 31.9 to 9.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Corporation from the patent "Zoom lens system". It has 10 elements and one
aspheric surface. The focal length is 8.1 to 28.76 mm at f/2.4 to 4.3, with a half field of 31.9 to
9.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d2 | d8 | d15 | d20 |
|---|---|---|---|---|---|---|---|
| 1 | 8.1 | 2.4 | 31.9 | 1.5 | 20.1 | 3.22 | 2.005883 |
| 2 | 18.2 | 3.4 | 14.3 | 8.29 | 7.48 | 10.78 | 2.008808 |
| 3 | 28.76 | 4.3 | 9.2 | 10.41 | 2.45 | 18.55 | 2.010404 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 35.643 | 3.44 | 1.48749 / 70.2 | element 1 |
| 2 | -65.415 | d2 | air |  |
| 3 | -98.93 | 1 | 1.83481 / 42.7 | element 2 |
| 4 | 10.61 | 2.33 | air |  |
| 5 | -24.066 | 1 | 1.83481 / 42.7 | element 3 |
| 6 | 35.348 | 2.38 | air |  |
| 7 | 32.636 | 2.18 | 1.80518 / 25.4 | element 4 |
| 8 | -34.13 | d8 | air |  |
| 9 | 11.98 | 2.25 | 1.62041 / 60.3 | element 5 |
| 10 | -361.657 | 0.25 | air |  |
| 11 | 10.143 | 2.7 | 1.58913 / 61.2 | element 6 |
| 12 | -51.515 | 3.4 | 1.80518 / 25.4 | element 7 |
| 13 | 9.91 | 1.88 | air |  |
| 14 | 13.132 | 3.09 | 1.58913 / 61.2 | element 8, asphere |
| 15 | 10.771 | d15 | air |  |
| 16 | 17.474 | 1 | 1.48749 / 70.2 | element 9 |
| 17 | 9.53 | 3.27 | 1.60311 / 60.7 | element 10 |
| 18 | -306.48 | 1.5 | air |  |
| 19 | infinity | 2 | 1.51633 / 64.1 |  |
| 20 | infinity | d20 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -5.4514E-04 | -1.0121E-05 | -1.031E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 8.1 | mm | 0.051 | printed | lens table of Table 2 in text.md |
| f_2 | focal length | position 2 | 18.2 | mm | 0.0728 | printed | lens table of Table 2 in text.md |
| f_3 | focal length | position 3 | 28.76 | mm | 0.115 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
