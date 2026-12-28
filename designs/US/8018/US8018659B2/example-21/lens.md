# Zoom lens, 13 elements, 6.053 to 29.96 mm, f/3.93 to 4.9

- lens: US8018659B2/example-21
- source: US8018659B2
- example: Numerical Example 21, TABLE-US-00082 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.053 to 29.96
- f_number: 3.93 to 4.9
- half_field_deg: 36.7 to 7.2
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Image forming optical system and electronic
image pickup apparatus equipped with same". It has 13 elements and 9 aspheric surfaces. The focal
length is 6.053 to 29.96 mm at f/3.93 to 4.9, with a half field of 36.7 to 7.2 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d9 | d14 | d15 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.05258 | 3.9319 | 36.7 | 0.59813 | 9.13911 | 5.89781 | 3.43477 | 5.93878 |
| 2 | 13.53416 | 3.9936 | 15.7 | 6.0372 | 3.70289 | 5.58816 | 3.58672 | 6.09094 |
| 3 | 29.95986 | 4.9005 | 7.2 | 8.3354 | 1.40179 | 1.20014 | 12.57052 | 1.50072 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.5141 | 0.8 | 2.14352 / 17.77 | element 1 |
| 2 | 12.4629 | 1.7 | air |  |
| 3 | infinity | 10.5 | 2.14352 / 17.77 |  |
| 4 | infinity | 0.2 | air |  |
| 5 | 28.3077 | 2.3 | 1.883 / 40.76 | element 2 |
| 6 | -42.1221 | 0.15 | air |  |
| 7 | 26.4718 | 2.5 | 1.8061 / 40.92 | element 3, asphere |
| 8 | -24.2438 | 0.1 | 1.63494 / 23.22 | element 4, asphere |
| 9 | -42.8986 | d9 | air | asphere |
| 10 | -41.5701 | 0.5 | 1.83481 / 42.71 | element 5 |
| 11 | 6.7905 | 1.2 | air |  |
| 12 | -16.3859 | 0.5 | 1.816 / 46.62 | element 6, asphere |
| 13 | 25.397 | 0.75 | 1.7 / 17 | element 7, asphere |
| 14 | -15.4254 | d14 | air | asphere |
| 15 | infinity | d15 | air | stop |
| 16 | 6.4966 | 2.5 | 1.83481 / 42.71 | element 8, asphere |
| 17 | -47.8593 | 0.15 | air | asphere |
| 18 | 8.7182 | 1.6 | 1.6968 / 55.53 | element 9 |
| 19 | -81.2701 | 0.5 | 2.00069 / 25.46 | element 10 |
| 20 | 4.3478 | d20 | air |  |
| 21 | 17.8837 | 1.6 | 1.5254 / 56.25 | element 11, asphere |
| 22 | -24.7081 | d22 | air |  |
| 23 | -8.9832 | 0.6 | 2.14352 / 17.77 | element 12 |
| 24 | -34.0351 | 0.15 | air |  |
| 25 | 13.3837 | 3.2 | 1.48749 / 70.23 | element 13 |
| 26 | -8.3263 | 0.7 | air |  |
| 27 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.7998 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 7 | -0.0776 | -4.9141E-05 | -1.716E-07 | -1.3616E-09 |
| 8 | -0.0823 | -7.7052E-05 | 2.0957E-06 | -9.2575E-09 |
| 9 | 0.1349 | -2.2956E-05 | -5.7365E-07 | 2.2042E-09 |
| 12 | -0.0767 | -1.7182E-03 | -3.8733E-05 | -8.4406E-07 |
| 13 | -0.2183 | -1.8719E-03 | -9.1285E-05 | 4.4244E-06 |
| 14 | 0.0761 | -1.581E-03 | -1.4913E-05 | -3.0111E-07 |
| 16 | -0.6292 | -2.2132E-05 | 3.7419E-06 | 1.4581E-07 |
| 17 | 10.3737 | 2.1824E-04 | 2.3661E-06 | 1.7479E-07 |
| 21 | -1.4069 | 1.776E-05 | -3.9515E-06 | -6.1963E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05258 | mm | 0.0242 | printed | TABLE-US-00082 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.79979 | mm | 0.006 | printed | TABLE-US-00082 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 36.7 deg, position 1 | 3.84 | mm | 0.0768 | printed | TABLE-US-00082 or the text next to it |
| f_2 | focal length | position 2 | 13.53416 | mm | 0.0541 | printed | TABLE-US-00082 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.79979 | mm | 0.00677 | printed | TABLE-US-00082 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.7 deg, position 2 | 3.84 | mm | 0.0768 | printed | TABLE-US-00082 or the text next to it |
| f_3 | focal length | position 3 | 29.95986 | mm | 0.12 | printed | TABLE-US-00082 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.79979 | mm | 0.015 | printed | TABLE-US-00082 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 7.2 deg, position 3 | 3.84 | mm | 0.0768 | printed | TABLE-US-00082 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
