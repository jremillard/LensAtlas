# Zoom lens, 6 elements, 6.2 to 18.6 mm, f/2.7 to 5.3

- lens: US7808720B2/table-1
- source: US7808720B2
- example: Table 1, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.2 to 18.6
- f_number: 2.7 to 5.3
- half_field_deg: 30.4 to 11
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Standard zoom lens system". It has 6 elements and 6
aspheric surfaces. The focal length is 6.2 to 18.6 mm at f/2.7 to 5.3, with a half field of 30.4 to
11 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 | d15 |
|---|---|---|---|---|---|---|---|
| 1 | 6.2 | 2.7 | 30.4 | 10.73 | 3.52 | 2.14 | 0.602467 |
| 2 | 11 | 3.7 | 17.7 | 4.11 | 8.41 | 1.55 | 0.612376 |
| 3 | 18.6 | 5.3 | 11 | 0.4 | 15.01 | 1 | 0.627405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 666.732 | 0.7 | 1.744 / 44.8 | element 1 |
| 2 | 5.613 | 1.42 | air |  |
| 3 | 12.029 | 1.8 | 1.6061 / 27.1 | element 2, asphere |
| 4 | -119.201 | d4 | air | asphere |
| 5 | 6.101 | 1.5 | 1.69003 / 52.9 | element 3, asphere |
| 6 | -28.949 | 0.1 | air | asphere |
| 7 | 9.274 | 1.5 | 1.7725 / 49.6 | element 4 |
| 8 | -9.274 | 1.58 | 1.69895 / 30.1 | element 5 |
| 9 | 3.26 | d9 | air |  |
| 10 | 17.199 | 1.9 | 1.54358 / 55.7 | element 6, asphere |
| 11 | -13.442 | d11 | air | asphere |
| 12 | infinity | 0.3 | 1.51633 / 64.1 |  |
| 13 | infinity | 0.51 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 15 | infinity | d15 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 2.7479E-04 | -3.1671E-05 | 2.806E-06 |
| 4 | 0 | -2.6778E-04 | -3.2889E-05 | 2.603E-06 |
| 5 | -1 | -5.2635E-05 | 1.7932E-05 | 1.6325E-06 |
| 6 | 0 | 2.0577E-04 | 1.9325E-05 | 2.0812E-06 |
| 10 | 0 | 4.3419E-04 | -2.6883E-05 | 3.4549E-08 |
| 11 | 0 | 9.1685E-04 | -6.0841E-05 | 8.1185E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.2 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_2 | focal length | position 2 | 11 | mm | 0.051 | printed | lens table of Table 1 in text.md |
| f_3 | focal length | position 3 | 18.6 | mm | 0.0744 | printed | lens table of Table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
