# Zoom lens, 6 elements, 6.421 to 18.471 mm, f/3.3 to 5.85

- lens: US7212351B2/table-22
- source: US7212351B2
- example: Table 22, in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.421 to 18.471
- f_number: 3.3 to 5.85
- half_field_deg: 31.9 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.421 to 18.471 mm
at f/3.3 to 5.85. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.421 | 3.302 | 31.9 | 10.803 | 5.397 | 1.987 |
| 2 | 10.973 | 4.327 | 18.5 | 4.592 | 4.411 | 6.555 |
| 3 | 18.471 | 5.852 | 11.05 | 0.55 | 5.324 | 10.921 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -32.124 | 1 | 1.8061 / 40.92 | element 1 |
| 2 | 5.093 | 1.276 | air | asphere |
| 3 | 9.074 | 1.9 | 1.80518 / 25.42 | element 2 |
| 4 | 101.12 | d4 | air |  |
| 5 | infinity | 0 | air | stop |
| 6 | 4.169 | 2.3 | 1.58913 / 61.14 | element 3, asphere |
| 7 | -8.891 | 0.7 | 1.90366 / 31.31 | element 4 |
| 8 | 25.399 | 2.4 | 1.497 / 81.54 | element 5 |
| 9 | -20.234 | d9 | air | asphere |
| 10 | -20.714 | 1 | 1.6935 / 53.21 | element 6, asphere |
| 11 | -128.281 | d11 | air |  |
| 12 | infinity | 0.86 | 1.53996 / 59.45 |  |
| 13 | infinity | 0.27 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.69 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | -6.9963E-04 | -3.8289E-05 | 1.6845E-06 | -9.9045E-08 |
| 6 | 0 | -1.8911E-04 | 2.5782E-05 | -2.604E-07 | 0 |
| 9 | 0 | 3.7473E-03 | 3.9515E-04 | -5.7133E-05 | 1.3231E-05 |
| 10 | -8.6949 | -2.346E-04 | 7.2885E-05 | -1.8393E-05 | 1.7472E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.421 | mm | 0.0257 | printed | lens table of Table 22 in text.md |
| f_2 | focal length | position 2 | 10.973 | mm | 0.0439 | printed | lens table of Table 22 in text.md |
| f_3 | focal length | position 3 | 18.471 | mm | 0.0739 | printed | lens table of Table 22 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
