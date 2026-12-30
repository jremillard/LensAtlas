# Zoom lens, 17 elements, 51 to 137.4 mm, f/2.92

- lens: US12196935B2/example-3
- source: US12196935B2
- example: Example 3, in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 51 to 137.4
- f_number: 2.92
- half_field_deg: 15.42 to 5.62
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by SIGMA CORPORATION from the patent "Imaging optical system". It has 17 elements and 3
aspheric surfaces. The focal length is 51 to 137.4 mm at f/2.92, with a half field of 15.42 to 5.62
degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 20 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d5 | d13 | d15 | d24 | d27 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 51 | 2.92 | 15.42 | 1.7317 | 12.6738 | 4.5835 | 3.4683 | 12.3091 | 29.464881 |
| 2 | 86.49 | 2.92 | 8.98 | 28.5482 | 9.1723 | 1.5647 | 8.6585 | 7.119 | 29.464524 |
| 3 | 137.4 | 2.92 | 5.62 | 41.1913 | 1.3 | 1.5 | 13.9783 | 1.7991 | 29.464064 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 105.2785 | 1.8 | 1.77047 / 29.74 | element 1 |
| 2 | 64.3162 | 6.9874 | 1.497 / 81.61 | element 2 |
| 3 | -399.319 | 0.15 | air |  |
| 4 | 54.1632 | 6.1609 | 1.437 / 95.1 | element 3 |
| 5 | 397.9567 | d5 | air |  |
| 6 | 1271.461 | 0.9 | 1.7725 / 49.63 | element 4 |
| 7 | 25.369 | 3.996 | air |  |
| 8 | -43.3814 | 0.9 | 1.55032 / 75.5 | element 5 |
| 9 | 350.587 | 0.15 | air |  |
| 10 | 46.1248 | 3.1439 | 1.92119 / 23.96 | element 6 |
| 11 | -270.489 | 1.5674 | air |  |
| 12 | -43.0197 | 0.9 | 1.7725 / 49.63 | element 7 |
| 13 | 254.3148 | d13 | air |  |
| 14 | 30.1953 | 4.5715 | 1.55332 / 71.69 | element 8, asphere |
| 15 | -171.058 | d15 | air | asphere |
| 16 | 40.8986 | 4.3056 | 1.59282 / 68.62 | element 9 |
| 17 | -102.548 | 0.15 | air |  |
| 18 | 86.3297 | 2.281 | 1.55032 / 75.5 | element 10 |
| 19 | 1116.683 | 1.561 | air |  |
| 20 | infinity | 1.2234 | air | stop |
| 21 | -257.798 | 0.9 | 1.73037 / 32.23 | element 11 |
| 22 | 22.051 | 3.1096 | air |  |
| 23 | -138.96 | 2.7156 | 1.497 / 81.61 | element 12 |
| 24 | -33.5734 | d24 | air |  |
| 25 | 25.2922 | 0.9 | 1.73037 / 32.23 | element 13 |
| 26 | 19.0764 | 3.4995 | 1.61997 / 63.88 | element 14 |
| 27 | 78.5849 | d27 | air |  |
| 28 | -152.998 | 2.4754 | 1.77047 / 29.74 | element 15 |
| 29 | -37.6723 | 0.9 | 1.59201 / 67.02 | element 16 |
| 30 | 24.1827 | 2.5703 | air | asphere |
| 31 | 88.8971 | 2.9492 | 1.48749 / 70.44 | element 17 |
| 32 | -58.5852 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 14 | 0 | -3.77793E-06 | -2.16177E-09 | 1.94118E-11 |
| 15 | 0 | 8.92318E-06 | -2.0976E-09 | 2.39209E-11 |
| 30 | 0 | -7.29476E-07 | -2.19744E-08 | 8.77E-11 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 51 | mm | 0.204 | printed | lens table of Example 3 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 29.4658 | mm | 0.118 | printed | lens table of Example 3 in text.md |
| f_2 | focal length | position 2 | 86.49 | mm | 0.346 | printed | lens table of Example 3 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 29.4659 | mm | 0.118 | printed | lens table of Example 3 in text.md |
| f_3 | focal length | position 3 | 137.4 | mm | 0.55 | printed | lens table of Example 3 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 29.4659 | mm | 0.118 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
