# Zoom lens, 8 elements, 5.6 to 16.8 mm, f/2.8 to 5.33

- lens: US7079328B2/lens-table-1
- source: US7079328B2
- example: Lens table 1, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.6 to 16.8
- f_number: 2.8 to 5.33
- half_field_deg: 29.43 to 9.68
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Corporation from the patent "Path-bending zoom optical system". It has 8
elements and 4 aspheric surfaces. The focal length is 5.6 to 16.8 mm at f/2.8 to 5.33, with a half
field of 29.43 to 9.68 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d13 | d15 |
|---|---|---|---|---|---|---|
| 1 | 5.6 | 2.8 | 29.43 | 13.1802 | 3.4399 | 3.4089 |
| 2 | 9.699 | 3.944 | 16.87 | 6.5072 | 3.9506 | 9.5712 |
| 3 | 16.8 | 5.334 | 9.68 | 0.1 | 13.6367 | 6.2923 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -12.1 | 8.3 | 1.5091 / 56.2 | element 1, asphere |
| 2 | infinity | 0.92 | air |  |
| 3 | -7.82 | 1.1 | 1.6204 / 60.3 | element 2, asphere |
| 4 | 17.62 | 1.9 | air |  |
| 5 | 32.07 | 1.62 | 1.7234 / 38 | element 3 |
| 6 | -20.18 | d6 | air |  |
| 7 | infinity | 0 | air | stop |
| 8 | 12.55 | 1.64 | 1.6204 / 60.3 | element 4, asphere |
| 9 | -19 | 0.78 | air |  |
| 10 | 5.96 | 2.02 | 1.4875 / 70.2 | element 5 |
| 11 | -43.51 | 0.1 | air |  |
| 12 | 18.74 | 1.1 | 1.7552 / 27.5 | element 6 |
| 13 | 4.11 | d13 | air |  |
| 14 | 22.73 | 1.3 | 1.6779 / 50.7 | element 7 |
| 15 | 9.9 | d15 | air |  |
| 16 | 13.96 | 2.3 | 1.4875 / 70.2 | element 8 |
| 17 | -8.06 | 0.1 | air | asphere |
| 18 | infinity | 1.2 | 1.5163 / 64.1 |  |
| 19 | infinity | 1.34 | 1.5477 / 62.8 |  |
| 20 | infinity | 0.3 | air |  |
| 21 | infinity | 0.75 | 1.5163 / 64.1 |  |
| 22 | infinity | 1.19 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 1 | 0 | 5.3449E-04 | -3.558E-06 | 3.3473E-08 |
| 3 | 0 | -1.9012E-04 | 3.2872E-06 | -1.0062E-07 |
| 8 | 0 | -3.6453E-04 | -1.0539E-06 | -5.2965E-08 |
| 17 | 0 | 1.2316E-03 | -1.8396E-05 | 1.9162E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.6 | mm | 0.051 | printed | lens table of Lens table 1 in text.md |
| f_2 | focal length | position 2 | 9.699 | mm | 0.0388 | printed | lens table of Lens table 1 in text.md |
| f_3 | focal length | position 3 | 16.8 | mm | 0.0672 | printed | lens table of Lens table 1 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints 56.36 degrees as the full field of position 3. It is taken as 19.36, as in its
  other examples with the same focal length.
