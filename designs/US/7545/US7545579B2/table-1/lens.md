# Zoom lens, 15 elements, 14.74 to 78.21 mm, f/2.87 to 5.04

- lens: US7545579B2/table-1
- source: US7545579B2
- example: Table 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 15
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.74 to 78.21
- f_number: 2.87 to 5.04
- half_field_deg: 42.56 to 9.27
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens system and image pick-up apparaus". It
has 15 elements and 5 aspheric surfaces. The focal length is 14.74 to 78.21 mm at f/2.87 to 5.04,
with a half field of 42.56 to 9.27 degrees. The table gives 3 positions.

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
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d14 | d19 | d22 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 14.74 | 2.87 | 42.56 | 1 | 29.974 | 7.455 | 3.896 | 5.05 | 5 |
| 2 | 33.96 | 4.06 | 20.75 | 15.734 | 8.438 | 6.598 | 3.955 | 6.514 | 17.557 |
| 3 | 78.21 | 5.04 | 9.27 | 50.015 | 1 | 9.852 | 1.5 | 7.518 | 30.785 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 500.000 | 1.8 | 1.8467 / 23.785 | element 1 |
| 2 | 101.447 | 5.091 | 1.7725 / 49.624 | element 2 |
| 3 | 1900.437 | 0.2 | air |  |
| 4 | 75.849 | 4.843 | 1.8350 / 42.984 | element 3 |
| 5 | 236.882 | d5 | air |  |
| 6 | 688.988 | 0.2 | 1.5273 / 44.348 | element 4, asphere |
| 7 | 125.517 | 1.6 | 1.8350 / 42.984 | element 5 |
| 8 | 16.547 | 8.068 | air |  |
| 9 | -75.218 | 1.1 | 1.8350 / 42.984 | element 6 |
| 10 | 35.720 | 1.206 | air |  |
| 11 | 37.867 | 4.619 | 1.8467 / 23.785 | element 7 |
| 12 | -62.091 | 1.282 | air |  |
| 13 | -38.000 | 1.1 | 1.8350 / 42.984 | element 8 |
| 14 | -60.969 | d14 | air |  |
| 15 | 17.363 | 4.662 | 1.5831 / 59.461 | element 9, asphere |
| 16 | -44.488 | 2.5 | air | asphere |
| 17 | infinity | 3 | air | stop |
| 18 | 29.129 | 1.2 | 1.9229 / 20.88 | element 10 |
| 19 | 15.230 | d19 | air |  |
| 20 | 24.413 | 5.336 | 1.4970 / 81.608 | element 11 |
| 21 | -13.540 | 0.9 | 1.8340 / 37.345 | element 12 |
| 22 | -21.800 | d22 | air |  |
| 23 | -34.509 | 2 | 1.8061 / 40.734 | element 13, asphere |
| 24 | -44.727 | d24 | air |  |
| 25 | -13.904 | 1 | 1.8340 / 37.345 | element 14 |
| 26 | -128.527 | 0.1 | air |  |
| 27 | 23.310 | 3.031 | 1.8467 / 23.785 | element 15, asphere |
| 28 | -1000.000 | d28 | air |  |
| 29 | infinity | 2.82 | 1.5168 / 64.198 | prism, filter or cover glass |
| 30 | infinity | 1 | air |  |
| 31 | infinity | 0.5 | 1.5567 / 58.649 | prism, filter or cover glass |
| 32 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.492E-05 | -2.805E-08 | 4.172E-11 | -3.731E-14 |
| 15 | 0 | -2.686E-05 | -4.953E-08 | 2.916E-10 | -8.762E-13 |
| 16 | 0 | 1.538E-05 | -2.549E-08 | 2.661E-10 | 0 |
| 23 | 0 | 7.124E-05 | -2.204E-07 | 1.241E-09 | 4.679E-13 |
| 27 | 0 | -9.611E-05 | 5.149E-07 | -2.641E-09 | 6.244E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.74 | mm | 0.059 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 1 | mm | 0.00737 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 33.96 | mm | 0.136 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 1 | mm | 0.0292 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 78.21 | mm | 0.313 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 1 | mm | 0.0391 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, 5, 6,
  7, 8, 9, 10, 11, 12, 13, 14, 15, 16, none, 18, 19, 20, 21, 22, 23, 24, 25, 26, 27, 28, 29, 30, 31,
  32.
