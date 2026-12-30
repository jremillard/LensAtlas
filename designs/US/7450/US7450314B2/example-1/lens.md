# Zoom lens, 9 elements, 6.62 to 31.74 mm, f/3.31 to 5.16

- lens: US7450314B2/example-1
- source: US7450314B2
- example: Example 1, in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.62 to 31.74
- f_number: 3.31 to 5.16
- half_field_deg: 34.01 to 6.97
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.62 to 31.74 mm at
f/3.31 to 5.16, with a half field of 34.01 to 6.97 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d7 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.62 | 3.31 | 34.005 | 0.57 | 11.18 | 0.38 | 3.34 | 4.54 |
| 2 | 14.58 | 4.38 | 14.955 | 5.03 | 6.03 | 2.69 | 7.88 | 3.23 |
| 3 | 31.74 | 5.16 | 6.975 | 9.28 | 0.43 | 0.22 | 13.49 | 2.28 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 13.131 | 3.17 | 1.497 / 81.54 | element 1, asphere |
| 2 | -145.288 | d2 | air | asphere |
| 3 | -37.836 | 0.8 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 9.35 | 2.19 | air | asphere |
| 5 | -8.965 | 0.7 | 1.58913 / 61.14 | element 3 |
| 6 | 29.209 | 1.48 | 1.92286 / 18.9 | element 4 |
| 7 | -28.126 | d7 | air |  |
| 8 | infinity | 0.37 | air | stop |
| 9 | 17.925 | 1.59 | 1.77377 / 47.17 | element 5, asphere |
| 10 | -6.8 | 0.61 | 1.78472 / 25.68 | element 6 |
| 11 | -19.935 | d11 | air |  |
| 12 | 4.41 | 1.97 | 1.76802 / 49.24 | element 7, asphere |
| 13 | 11.157 | 0.51 | 2.00069 / 25.46 | element 8 |
| 14 | 3.55 | d14 | air |  |
| 15 | 41.001 | 2.35 | 1.80518 / 25.42 | element 9 |
| 16 | -14.105 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | -2.41125E-05 | -3.21539E-07 | 0 | 0 |
| 2 | 0 | -6.80953E-06 | -3.70482E-08 | 0 | 0 |
| 3 | 0 | 3.5064E-04 | -4.49378E-06 | 1.59282E-07 | -2.37981E-09 |
| 4 | -1.061 | 3.44906E-04 | 1.17809E-05 | -2.5821E-07 | 2.30813E-08 |
| 9 | 0.748 | -6.22558E-05 | 2.61058E-07 | 2.30167E-07 | -1.23545E-07 |
| 12 | -0.044 | -1.4265E-04 | 1.82011E-06 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.62 | mm | 0.0265 | printed | lens table of Example 1 in text.md |
| f_2 | focal length | position 2 | 14.58 | mm | 0.0583 | printed | lens table of Example 1 in text.md |
| f_3 | focal length | position 3 | 31.74 | mm | 0.127 | printed | lens table of Example 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
