# Camera lens, 17 elements, 18.59 mm, f/3.63

- lens: US9477070B2/example-4
- source: US9477070B2
- example: Example 4, TABLE-US-00013 in text.md
- type: camera lens
- elements: 17
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.59
- f_number: 3.63
- half_field_deg: 41.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Zoom lens and imaging apparatus". It has 17
elements and 7 aspheric surfaces. The focal length is 18.59 mm at f/3.63, with a half field of 41.1
degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 17.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 41.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 103.88036 | 1.61 | 1.92286 / 18.9 | element 1 |
| 2 | 59.15812 | 5.918 | 1.59282 / 68.63 | element 2 |
| 3 | 1838.34395 | 0.1 | air |  |
| 4 | 47.72259 | 3.995 | 1.755 / 52.32 | element 3 |
| 5 | 130.00395 | 0.5 | air |  |
| 6 | 360.35602 | 0.45 | 1.51876 / 54.04 | element 4, asphere |
| 7 | 215.93871 | 1.1 | 1.83481 / 42.73 | element 5 |
| 8 | 14.84017 | 6.467 | air |  |
| 9 | -44.50188 | 0.85 | 1.883 / 40.76 | element 6 |
| 10 | 100.13723 | 0.46 | air |  |
| 11 | 31.94919 | 4.7 | 1.92286 / 18.9 | element 7 |
| 12 | -55.49928 | 3.381 | air |  |
| 13 | -25.37337 | 1 | 1.8208 / 42.71 | element 8, asphere |
| 14 | -624.86181 | 18.651 | air | asphere |
| 15 | 24.703 | 3.286 | 1.58913 / 61.15 | element 9, asphere |
| 16 | -60.30917 | 1.1 | air | asphere |
| 17 | infinity | 3 | air | stop |
| 18 | 27.98816 | 4.41 | 1.497 / 81.54 | element 10 |
| 19 | -15.48498 | 0.7 | 1.92119 / 23.96 | element 11 |
| 20 | -50.49745 | 1.5 | air |  |
| 21 | -48.09361 | 3.01 | 1.91082 / 35.25 | element 12 |
| 22 | -15.19582 | 0.8 | 1.7432 / 49.34 | element 13 |
| 23 | 50.77042 | 6.934 | air |  |
| 24 | 25.37291 | 4 | 1.7433 / 49.33 | element 14, asphere |
| 25 | -24.62087 | 4.5 | air | asphere |
| 26 | -23.2393 | 0.81 | 1.83481 / 42.73 | element 15 |
| 27 | 20.00346 | 3 | 1.54814 / 45.79 | element 16 |
| 28 | 651.99376 | 2 | air |  |
| 29 | -100.01989 | 2.515 | 1.48749 / 70.23 | element 17 |
| 30 | -44.83191 | 3 | air |  |
| 31 | infinity | 2.85 | 1.5168 / 64.2 |  |
| 32 | infinity | 13.843 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.1914853E-06 | 1.3104421E-05 | 3.7037981E-07 | -6.4078545E-08 | 5.996576E-10 | 7.7292645E-11 | 4.3413919E-13 |
| 13 | 0 | -1.2524613E-04 | -1.8971325E-05 | -1.2562888E-06 | 4.4098868E-07 | 2.2272942E-08 | -2.1891153E-09 | -2.9013364E-10 |
| 14 | 0 | -1.4444755E-04 | -6.0280369E-06 | -1.8138685E-06 | 1.4598212E-07 | 5.7808381E-08 | 8.4800715E-10 | -6.7804692E-10 |
| 15 | 0 | -1.4108481E-05 | 8.3073286E-07 | -2.6352225E-07 | 2.0884637E-08 | -1.3321442E-08 | 1.212872E-09 | 4.0867175E-10 |
| 16 | 0 | -4.6893838E-06 | 4.9262752E-07 | 1.9179768E-07 | -7.6707902E-08 | 1.3827505E-09 | 1.9527379E-09 | -5.2711634E-11 |
| 24 | 0 | 4.4349522E-07 | -1.2794733E-05 | -6.1804577E-07 | 1.7360799E-07 | 1.276226E-08 | -2.3649643E-09 | -2.306051E-10 |
| 25 | 0 | 1.5647717E-05 | 1.5538889E-05 | 1.223826E-06 | 3.6776488E-08 | -2.1895689E-10 | -1.2447311E-09 | -7.5068411E-11 |

| surface | A10 | A11 | A12 | A13 | A14 | A15 | A16 |
|---|---|---|---|---|---|---|---|
| 6 | -8.4606501E-14 | 0 | 0 | 0 | 0 | 0 | 0 |
| 13 | -7.4405934E-12 | 1.1691866E-12 | 3.4384694E-13 | 1.4485595E-14 | -7.4042588E-15 | 1.5272525E-16 | 1.9197154E-17 |
| 14 | -3.7556369E-11 | 2.7173908E-12 | 1.3090765E-12 | -6.1902183E-14 | -5.6773798E-14 | 1.0054082E-14 | -4.9347072E-16 |
| 15 | -5.1230441E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | -2.1606078E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 24 | 2.9903223E-11 | 0 | 0 | 0 | 0 | 0 | 0 |
| 25 | 1.6053955E-11 | 0 | 0 | 0 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.59 | mm | 0.0744 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
