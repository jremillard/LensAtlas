# Zoom lens, 9 elements, 4.59 to 13.38 mm, f/3.48 to 4.45

- lens: US8526119B2/table-11
- source: US8526119B2
- example: TABLE-US-00011 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.59 to 13.38
- f_number: 3.48 to 4.45
- half_field_deg: 35.92 to 12.54
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Samsung Electronics Co., Ltd. from the patent "Compact zoom lens". It has 9 elements
and 8 aspheric surfaces. The focal length is 4.59 to 13.38 mm at f/3.48 to 4.45, with a half field
of 35.92 to 12.54 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 4.59 | 3.48 | 35.92 | 0.351 | 4.811 | 4.728 | 1.374 |
| 2 | 7.73 | 3.81 | 21.73 | 2.877 | 2.285 | 2.799 | 3.303 |
| 3 | 13.38 | 4.45 | 12.54 | 4.812 | 0.35 | 0.588 | 5.514 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 23.363 | 0.52 | 1.94595 / 17.98 | element 1 |
| 2 | 6.800 | 1.241 | air |  |
| 3 | infinity | 5.9 | 1.88300 / 40.80 | prism, filter or cover glass |
| 4 | infinity | 0.2 | air |  |
| 5 | 8.534 | 1.489 | 1.75501 / 51.16 | element 2, asphere |
| 6 | -18.719 | d6 | air | asphere |
| 7 | 103.282 | 0.38 | 1.83481 / 42.72 | element 3 |
| 8 | 5.289 | 0.628 | air |  |
| 9 | -11.410 | 0.33 | 1.83481 / 42.72 | element 4 |
| 10 | 6.870 | 0.769 | 1.94595 / 17.98 | element 5 |
| 11 | 39.797 | d11 | air |  |
| 12 | 5.838 | 1.112 | 1.49710 / 81.56 | element 6, asphere |
| 13 | -17.386 | 0.67 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 8.999 | 0.98 | 1.49710 / 81.56 | element 7, asphere |
| 16 | -13.071 | d16 | air | asphere |
| 17 | 10.906 | 1.19 | 1.49710 / 81.56 | element 8, asphere |
| 18 | -8.197 | 0.642 | air | asphere |
| 19 | -6.850 | 0.4 | 1.94595 / 17.98 | element 9 |
| 20 | 16.108 | 3.87 | air |  |
| 21 | infinity | 0.8 | 1.51680 / 64.20 | prism, filter or cover glass |
| 22 | infinity | 0.9 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.74626E-04 | 1.12437E-05 | -1.6313E-06 | 1.42745E-07 |
| 6 | 0 | 4.4571E-05 | 1.28589E-05 | -1.46871E-06 | 1.40208E-07 |
| 12 | 0 | -9.40814E-04 | -2.58808E-04 | 7.86859E-05 | -8.24435E-06 |
| 13 | 0 | 4.06094E-04 | -2.5795E-04 | 7.86552E-05 | -8.19287E-06 |
| 15 | 0 | -3.10108E-06 | 8.21332E-05 | -2.41434E-05 | 3.50987E-06 |
| 16 | 0 | 6.53024E-04 | 1.36385E-04 | -4.32446E-05 | 5.8126E-06 |
| 17 | 0 | 3.89439E-04 | 3.1668E-04 | -1.09023E-04 | 1.69552E-05 |
| 18 | 0 | 1.41938E-03 | 4.48397E-04 | -1.51077E-04 | 2.27742E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.59 | mm | 0.0184 | printed | TABLE-US-00011 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.9 | mm | 0.00823 | printed | TABLE-US-00011 or the text next to it |
| f_2 | focal length | position 2 | 7.73 | mm | 0.0309 | printed | TABLE-US-00011 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.9 | mm | 0.0103 | printed | TABLE-US-00011 or the text next to it |
| f_3 | focal length | position 3 | 13.38 | mm | 0.0535 | printed | TABLE-US-00011 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.9 | mm | 0.0271 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The text gives the place of the stop: on the image side of the third lens group.
