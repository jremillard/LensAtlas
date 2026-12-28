# Zoom lens, 18 elements, 12.36 to 98.01 mm, f/4.08

- lens: US10061106B2/example-15
- source: US10061106B2
- example: Example 15, TABLE-US-00015 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 12.36 to 98.01
- f_number: 4.08
- half_field_deg: 41.49 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 18 elements and 6 aspheric surfaces. The focal length is 12.36 to 98.01 mm at f/4.08,
with a half field of 41.49 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d12 | d24 | d27 |
|---|---|---|---|---|---|---|---|
| 1 | 12.36 | 4.08 | 41.495 | 0.9 | 38.09 | 2.84 | 3.99 |
| 2 | 34.63 | 4.08 | 16.86 | 25.97 | 14.02 | 10.91 | 12.18 |
| 3 | 98.01 | 4.08 | 6.065 | 53.97 | 1.3 | 20.96 | 13.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 94.549 | 2.5 | 1.85478 / 24.8 | element 1 |
| 2 | 68.094 | 7.1 | 1.497 / 81.54 | element 2 |
| 3 | -51694.132 | 0.15 | air |  |
| 4 | 61.764 | 5.04 | 1.497 / 81.54 | element 3 |
| 5 | 179.112 | d5 | air |  |
| 6 | -1061.313 | 1.65 | 1.88227 / 37.18 | element 4, asphere |
| 7 | 15.238 | 7.37 | air | asphere |
| 8 | -21.012 | 1 | 1.59282 / 68.62 | element 5 |
| 9 | 40.169 | 4.69 | 2.00069 / 25.46 | element 6 |
| 10 | -36.096 | 1.35 | air |  |
| 11 | -20.354 | 1.2 | 1.83481 / 42.73 | element 7 |
| 12 | -38.76 | d12 | air |  |
| 13 | infinity | 1.5 | air | stop |
| 14 | 23.691 | 4.57 | 1.58253 / 59.32 | element 8, asphere |
| 15 | -426.121 | 4.89 | air | asphere |
| 16 | 282.161 | 3.09 | 1.497 / 81.54 | element 9 |
| 17 | -38.945 | 0.5 | air |  |
| 18 | 80.781 | 1 | 1.91082 / 35.25 | element 10 |
| 19 | 17.475 | 4.79 | 1.497 / 81.54 | element 11 |
| 20 | -108.796 | 1.2 | air |  |
| 21 | 30.543 | 0.8 | 1.85478 / 24.8 | element 12 |
| 22 | 21.495 | 0.01 | 1.56384 / 60.67 | element 13 |
| 23 | 21.495 | 3.98 | 1.58253 / 59.32 | element 14 |
| 24 | -217.658 | d24 | air | asphere |
| 25 | 447.009 | 0.9 | 1.83481 / 42.73 | element 15 |
| 26 | 11.964 | 3.2 | 1.80809 / 22.76 | element 16 |
| 27 | 20.628 | d27 | air |  |
| 28 | 30 | 1.4 | 2.001 / 29.13 | element 17 |
| 29 | 20.227 | 9.98 | 1.51593 / 64.25 | element 18 |
| 30 | -30.226 | 13.77 | air | asphere |
| 31 | infinity | 4 | 1.51633 / 64.14 |  |
| 32 | infinity | 0.8 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | -3.8882E-06 | 1.87086E-07 | -7.95151E-10 | 1.25527E-12 | 0 | 0 |
| 7 | 0 | -2.7773E-05 | 8.80767E-08 | 1.51145E-09 | -7.73362E-12 | 1.5363E-14 | -1.43758E-16 |
| 14 | 0 | -1.05694E-05 | -6.4547E-08 | 1.20208E-10 | 1.00841E-12 | 0 | 0 |
| 15 | 0 | 1.25817E-05 | -8.27502E-08 | 2.56287E-10 | 6.01735E-13 | 0 | 0 |
| 24 | 0 | 5.60083E-07 | 1.19957E-08 | -8E-11 | 0 | 0 | 0 |
| 30 | 0 | 5.86052E-06 | -3.89769E-08 | 5.06557E-11 | -1.39335E-13 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 12.36 | mm | 0.0494 | printed | TABLE-US-00015 or the text next to it |
| f_2 | focal length | position 2 | 34.63 | mm | 0.139 | printed | TABLE-US-00015 or the text next to it |
| f_3 | focal length | position 3 | 98.01 | mm | 0.392 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
