# Zoom lens, 19 elements, 72.1 to 289 mm, f/4.6 to 5.88

- lens: US10877241B2/data-7
- source: US10877241B2
- example: Numerical Data 7, in text.md
- type: zoom lens
- elements: 19
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 289
- f_number: 4.6 to 5.88
- half_field_deg: 16.7 to 4.28
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
19 elements and 2 aspheric surfaces. The focal length is 72.1 to 289 mm at f/4.6 to 5.88, with
a half field of 16.7 to 4.28 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Materials are the refractive index at 0.4358 um (the Abbe numbers are at the d line).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d10 | d13 | d16 | d25 | d28 | d33 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 4.6 | 16.7 | 2.89 | 18.49 | 4.79 | 8.65 | 17.79 | 11.22 | 12.911916 |
| 2 | 144.31 | 5.68 | 8.53 | 35.97 | 9.43 | 7.18 | 4.58 | 12.22 | 11.73 | 28.707886 |
| 3 | 289 | 5.88 | 4.28 | 67.62 | 1.61 | 10.58 | 1.04 | 0.99 | 17.44 | 42.221613 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.619 | 5.07 | 1.59349 / 67 | element 1 |
| 2 | 477.088 | 0.2 | air | |
| 3 | 94.318 | 2 | 1.65412 / 39.7 | element 2 |
| 4 | 44.281 | 7.13 | 1.497 / 81.5 | element 3 |
| 5 | 222.372 | d5 | air | |
| 6 | 1259.011 | 1.1 | 1.72916 / 54.7 | element 4 |
| 7 | 78.807 | 1.32 | air | |
| 8 | -113.995 | 1.1 | 1.7725 / 49.6 | element 5 |
| 9 | 33.312 | 2.4 | 1.85478 / 24.8 | element 6 |
| 10 | 99.141 | d10 | air | |
| 11 | infinity | 0.5 | air | stop |
| 12 | 37.066 | 3.64 | 1.53775 / 74.7 | element 7 |
| 13 | -116.53 | d13 | air | |
| 14 | -27.627 | 1.2 | 1.72825 / 28.5 | element 8 |
| 15 | 33.492 | 3.51 | 1.92119 / 24 | element 9 |
| 16 | -78.748 | d16 | air | |
| 17 | -2860.926 | 2.89 | 1.51633 / 64.1 | element 10 |
| 18 | -29.644 | 0.15 | air | |
| 19 | 81.848 | 4.26 | 1.51742 / 52.4 | element 11 |
| 20 | -24.495 | 1.2 | 2.0509 / 26.9 | element 12 |
| 21 | 63.979 | 0.87 | air | |
| 22 | 520.261 | 2.46 | 1.69895 / 30.1 | element 13 |
| 23 | -47.925 | 0.15 | air | |
| 24 | 41.136 | 3.37 | 1.72047 / 34.7 | element 14 |
| 25 | -147.384 | d25 | air | |
| 26 | 1790.92 | 2.12 | 1.8081 / 22.8 | element 15 |
| 27 | -60.946 | 1 | 1.804 / 46.5 | element 16 |
| 28 | 30.204 | d28 | air | |
| 29 | -102.729 | 1.2 | 1.497 / 81.5 | element 17 |
| 30 | 53.334 | 5.63 | 1.6134 / 44.3 | element 18 |
| 31 | -65.106 | 3.37 | air | |
| 32 | -29.146 | 1.8 | 1.497 / 81.5 | element 19, asphere |
| 33 | -118.468 | d33 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 32 | 1.52417E+00 | -1.16506E-05 | 2.03132E-08 | 1.48328E-10 | -1.42916E-13 |
| 33 | 0 | -2.24227E-05 | 1.64688E-08 | 6.39811E-11 | -1.79580E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Numerical Data 7 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.95 | mm | 0.0518 | printed | lens table of Numerical Data 7 in text.md |
| f_2 | focal length | position 2 | 144.31 | mm | 0.577 | printed | lens table of Numerical Data 7 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 28.75 | mm | 0.115 | printed | lens table of Numerical Data 7 in text.md |
| f_3 | focal length | position 3 | 289 | mm | 1.16 | printed | lens table of Numerical Data 7 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 42.22 | mm | 0.169 | printed | lens table of Numerical Data 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
