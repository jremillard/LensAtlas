# Camera lens, 19 elements, 35.76 mm, f/1.23

- lens: US11835790B2/example-2
- source: US11835790B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: camera lens
- elements: 19
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.76
- f_number: 1.23
- half_field_deg: 31.17
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by CANON KABUSHIKI KAISHA from the patent "Optical system and image pickup apparatus
having the same". It has 19 elements and 4 aspheric surfaces. The focal length is 35.76 mm at
f/1.23, with a half field of 31.17 degrees.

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
- Half field: 31.17 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -243.304 | 3 | 1.48749 / 70.2 | element 1, asphere |
| 2 | 30.394 | 8.01 | air | asphere |
| 3 | 125.03 | 6.06 | 1.883 / 40.8 | element 2 |
| 4 | -164.273 | 4.92 | air |  |
| 5 | -46.678 | 2.2 | 1.57501 / 41.5 | element 3 |
| 6 | 73.533 | 12.37 | 1.883 / 40.8 | element 4 |
| 7 | -71.171 | 5.8 | air |  |
| 8 | -43.459 | 2.5 | 1.6727 / 32.1 | element 5 |
| 9 | -2116.35 | 0.2 | air |  |
| 10 | 73.937 | 6.51 | 1.83481 / 42.7 | element 6 |
| 11 | -125.281 | 11.4 | air |  |
| 12 | 374.914 | 4.5 | 1.90043 / 37.4 | element 7 |
| 13 | -74.077 | 0.87 | air |  |
| 14 | -89.448 | 5.74 | 1.53775 / 74.7 | element 8 |
| 15 | -31.579 | 1.8 | 1.66565 / 35.6 | element 9 |
| 16 | -137.953 | 0.2 | air |  |
| 17 | infinity | 4.59 | air | stop |
| 18 | -46.163 | 1.2 | 1.66565 / 35.6 | element 10 |
| 19 | 21.459 | 1 | 1.60401 / 20.8 | element 11 |
| 20 | 22.576 | 12.74 | 1.59522 / 67.7 | element 12 |
| 21 | -52.156 | 1.2 | air |  |
| 22 | -39.117 | 1.5 | 1.66565 / 35.6 | element 13 |
| 23 | -78.75 | 0.2 | air |  |
| 24 | 55.14 | 7.75 | 1.95375 / 32.3 | element 14 |
| 25 | -62.638 | 0.2 | air |  |
| 26 | -106.367 | 5.16 | 1.603 / 65.4 | element 15 |
| 27 | -34.5 | 1.5 | 1.6398 / 34.5 | element 16 |
| 28 | 184.058 | 0.79 | air |  |
| 29 | 628.441 | 1.5 | 1.6727 / 32.1 | element 17 |
| 30 | 29.606 | 4.84 | 1.95375 / 32.3 | element 18 |
| 31 | 41.683 | 3.4 | air |  |
| 32 | 69.868 | 4.29 | 1.854 / 40.4 | element 19, asphere |
| 33 | -294.048 | 18 | air | asphere |
| 34 | infinity | 1.3 | 1.559 / 60 |  |
| 35 | infinity | 0.66 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.65538E-06 | -4.91395E-10 | 8.01708E-13 | 0 |
| 2 | 0 | -3.13244E-06 | -2.68424E-09 | -5.37804E-13 | 0 |
| 32 | 0 | -7.04416E-06 | -1.14087E-08 | -1.16799E-10 | 3.26239E-13 |
| 33 | 0 | 1.94361E-06 | -1.13739E-08 | -9.55862E-11 | 3.14967E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.76 | mm | 0.143 | printed | TABLE-US-00002 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 19.5 | mm | 0.078 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
