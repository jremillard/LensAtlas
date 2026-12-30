# Zoom lens, 18 elements, 72.1 to 194.96 mm, f/2.89

- lens: US10877241B2/data-3
- source: US10877241B2
- example: Numerical Data 3, in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: constant index
- configurations: 3
- object: infinity
- focal_length_mm: 72.1 to 194.96
- f_number: 2.89
- half_field_deg: 16.7 to 6.33
- wavelength_um: 0.4358
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
18 elements and 4 aspheric surfaces. The focal length is 72.1 to 194.96 mm at f/2.89, with a
half field of 16.7 to 6.33 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d10 | d20 | d27 | d29 | d33 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 72.1 | 2.89 | 16.7 | 4.54 | 10.8 | 7.41 | 10.35 | 19.4 | 12.92927 |
| 2 | 119.18 | 2.89 | 10.29 | 41.92 | 6.26 | 4.76 | 6.22 | 19.47 | 24.169562 |
| 3 | 194.96 | 2.89 | 6.33 | 71.68 | 2.08 | 1.92 | 0.89 | 20.24 | 35.773322 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 113.172 | 7.56 | 1.59522 / 67.7 | element 1 |
| 2 | 1056.983 | 0.2 | air | |
| 3 | 102.105 | 2.7 | 1.6134 / 44.3 | element 2 |
| 4 | 51.784 | 10.83 | 1.43875 / 94.7 | element 3 |
| 5 | 253.046 | d5 | air | |
| 6 | 237.089 | 1.4 | 1.59282 / 68.6 | element 4 |
| 7 | 39.178 | 6.19 | air | |
| 8 | -85.365 | 1.4 | 1.70416 / 37.8 | element 5 |
| 9 | 53.194 | 4.16 | 1.85478 / 24.8 | element 6 |
| 10 | 1078.556 | d10 | air | |
| 11 | infinity | 1 | air | stop |
| 12 | 53.866 | 4.27 | 2.00077 / 26.1 | element 7 |
| 13 | 538.275 | 1.08 | air | |
| 14 | 71.958 | 1.4 | 1.85685 / 40.2 | element 8 |
| 15 | 22.692 | 10.52 | 1.49691 / 81.6 | element 9 |
| 16 | -82.495 | 2.01 | air | |
| 17 | -37.108 | 1.4 | 1.77057 / 32.8 | element 10 |
| 18 | 140.883 | 0.15 | air | |
| 19 | 39.57 | 5.2 | 1.81896 / 24.8 | element 11 |
| 20 | 407.027 | d20 | air | |
| 21 | 351.705 | 1.4 | 2.05109 / 26.9 | element 12 |
| 22 | 30.854 | 9.91 | 1.52384 / 77.4 | element 13 |
| 23 | -52.724 | 0.09 | air | |
| 24 | 123.194 | 3.52 | 1.72969 / 54.7 | element 14 |
| 25 | -119.076 | 0.2 | air | |
| 26 | 52.826 | 4.71 | 1.72956 / 54.7 | element 15 |
| 27 | -282.122 | d27 | air | |
| 28 | 223.534 | 1.1 | 1.55332 / 71.7 | element 16, asphere |
| 29 | 22.184 | d29 | air | asphere |
| 30 | -63.362 | 3.36 | 1.85478 / 24.8 | element 17 |
| 31 | -35.968 | 10.73 | air | |
| 32 | -20.032 | 2 | 1.55332 / 71.7 | element 18, asphere |
| 33 | -42.741 | d33 | air | asphere, to the image |

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 28 | 0 | 5.18853E-06 | -7.31532E-09 | 9.88642E-12 | -9.60351E-15 |
| 29 | 0 | 4.82149E-06 | 4.51882E-10 | 1.78331E-11 | -2.21788E-14 |
| 32 | -1.12051E+00 | 1.07692E-05 | 1.38612E-08 | 4.46577E-12 | -5.05179E-15 |
| 33 | 0 | 1.09708E-05 | -3.53804E-11 | 1.27312E-11 | -2.70651E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 72.1 | mm | 0.288 | printed | lens table of Numerical Data 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 12.94 | mm | 0.0518 | printed | lens table of Numerical Data 3 in text.md |
| f_2 | focal length | position 2 | 119.18 | mm | 0.477 | printed | lens table of Numerical Data 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 24.2 | mm | 0.0968 | printed | lens table of Numerical Data 3 in text.md |
| f_3 | focal length | position 3 | 194.96 | mm | 0.78 | printed | lens table of Numerical Data 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 35.77 | mm | 0.143 | printed | lens table of Numerical Data 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
