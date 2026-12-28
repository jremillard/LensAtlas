# Zoom lens, 14 elements, 16.488 to 34.049 mm, f/4.12

- lens: US12645059B2/example-4
- source: US12645059B2
- example: Example 4, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.488 to 34.049
- f_number: 4.12
- half_field_deg: 56.7 to 33.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 14 elements and 7 aspheric surfaces. The focal length is 16.488 to 34.049
mm at f/4.12, with a half field of 56.7 to 33.2 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d17 | d20 | d25 |
|---|---|---|---|---|---|---|---|
| 1 | 16.488 | 4.12 | 56.7 | 17.003 | 1.974 | 3.781 | 15.864 |
| 2 | 24.551 | 4.12 | 43.1 | 6.086 | 0.977 | 3.878 | 27.468 |
| 3 | 34.049 | 4.12 | 33.2 | 0.113 | 0.076 | 4.615 | 40.874 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 45.94645 | 1.875 | 1.80996 / 47 | element 1 |
| 2 | 17.46512 | 3.75 | air |  |
| 3 | 24.01204 | 1.75 | 1.67763 / 57.62 | element 2, asphere |
| 4 | 12.54385 | 10.314 | air | asphere |
| 5 | -34.34395 | 1.516 | 1.50914 / 78.59 | element 3 |
| 6 | 67.418 | 0.315 | air |  |
| 7 | 42.48759 | 3.821 | 1.90366 / 31.34 | element 4 |
| 8 | -94.40639 | d8 | air |  |
| 9 | 23.86239 | 2.091 | 1.94235 / 27.54 | element 5 |
| 10 | 13.7367 | 3.085 | 1.7185 / 48.14 | element 6 |
| 11 | 44.86878 | 3.128 | air | asphere |
| 12 | infinity | 1.5 | air | stop |
| 13 | 37.32703 | 1.511 | 1.89153 / 36.84 | element 7 |
| 14 | 14.91571 | 6.37 | 1.53775 / 74.7 | element 8 |
| 15 | -32.04705 | 0.653 | air |  |
| 16 | 63.19798 | 6.08 | 1.51633 / 64.06 | element 9, asphere |
| 17 | -15.00152 | d17 | air | asphere |
| 18 | 81.41728 | 3.076 | 1.92286 / 18.9 | element 10 |
| 19 | -36.28235 | 1.068 | 1.84584 / 35.46 | element 11 |
| 20 | 17.18765 | d20 | air |  |
| 21 | 94.48193 | 7.398 | 1.6516 / 58.54 | element 12 |
| 22 | -13.58684 | 0.8 | 1.92495 / 34.39 | element 13 |
| 23 | 98.57139 | 0.378 | air |  |
| 24 | 1118.40337 | 4.122 | 1.55332 / 71.68 | element 14, asphere |
| 25 | -37.80233 | d25 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 3 | 0 | 1.4943485E-05 | -1.1290771E-07 | 4.0636448E-10 | -6.2810017E-13 | -1.5285963E-16 |
| 4 | -0.422185 | 5.6582471E-06 | -1.4993013E-07 | -3.6447151E-10 | 4.1270077E-12 | -2.0561067E-14 |
| 11 | 0 | 3.872057E-05 | 1.1569647E-07 | 1.6575319E-09 | -2.1311334E-11 | 2.3618035E-13 |
| 16 | 0 | -2.502491E-05 | 9.3217317E-09 | 2.4712402E-10 | -2.2170233E-12 | 1.1289063E-14 |
| 17 | 0 | 4.3635057E-05 | -1.6204647E-07 | 7.739401E-10 | -2.2850571E-12 | -2.9035005E-15 |
| 24 | 0 | 7.1281423E-05 | -2.8252503E-07 | 1.0631111E-09 | -3.2357701E-12 | 3.9203312E-15 |
| 25 | 0 | 3.2343555E-05 | -5.2216026E-08 | -9.9969435E-11 | 2.1709862E-12 | -7.7904394E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.488 | mm | 0.066 | printed | TABLE-US-00010 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 15.864 | mm | 0.0635 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 24.551 | mm | 0.0982 | printed | TABLE-US-00010 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 27.468 | mm | 0.11 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 34.049 | mm | 0.136 | printed | TABLE-US-00010 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 40.874 | mm | 0.163 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
