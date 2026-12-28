# Zoom lens, 12 elements, 4.76 to 13.6 mm, f/3.39 to 5.1

- lens: US7982966B2/example-1
- source: US7982966B2
- example: Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.76 to 13.6
- f_number: 3.39 to 5.1
- half_field_deg: 40.05 to 15.04
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Nikon Corporation from the patent "Zoom lens, optical apparatus, and method for
forming an image of an object". It has 12 elements and 4 aspheric surfaces. The focal length is 4.76
to 13.6 mm at f/3.39 to 5.1, with a half field of 40.05 to 15.04 degrees. The table gives 3
positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d8 | d13 | d19 | d24 | d28 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.76 | 3.39 | 40.05 | 1.2108 | 6.4865 | 5.9585 | 5.1473 | 0.606631 |
| 2 | 10.895 | 4.5 | 18.62 | 5.8514 | 1.846 | 2.3201 | 8.7857 | 0.609605 |
| 3 | 13.6 | 5.1 | 15.04 | 6.6474 | 1.05 | 1.1 | 10.0058 | 0.61163 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 18.5837 | 0.8 | 1.94594 / 17.98 | element 1 |
| 2 | 9.2523 | 1.95 | air |  |
| 3 | 21.1675 | 0.8 | 1.94594 / 17.98 | element 2 |
| 4 | 12.1051 | 1.95 | air |  |
| 5 | infinity | 10 | 1.883 / 40.76 |  |
| 6 | infinity | 0.3 | air |  |
| 7 | 16.6856 | 2.59 | 1.77377 / 47.17 | element 3, asphere |
| 8 | -17.486 | d8 | air |  |
| 9 | 120.1506 | 0.8 | 1.85135 / 40.1 | element 4 |
| 10 | 8.6224 | 1.45 | air | asphere |
| 11 | -11.4881 | 0.8 | 1.816 / 46.62 | element 5 |
| 12 | 8.5611 | 1.31 | 1.94594 / 17.98 | element 6 |
| 13 | -462.6937 | d13 | air |  |
| 14 | 6.254 | 1.52 | 1.58913 / 61.25 | element 7, asphere |
| 15 | -23.4186 | 0.5 | air |  |
| 16 | infinity | 0.5 | air | stop |
| 17 | 16.9167 | 1.87 | 1.6516 / 58.55 | element 8 |
| 18 | -3.8752 | 0.8 | 1.83481 / 42.71 | element 9 |
| 19 | 9.4841 | d19 | air |  |
| 20 | 11.5818 | 2.15 | 1.60602 / 57.44 | element 10 |
| 21 | -10.2025 | 0.2 | air | asphere |
| 22 | 5.6247 | 2.05 | 1.497 / 81.54 | element 11 |
| 23 | 36.4651 | 0.8 | 1.92286 / 20.88 | element 12 |
| 24 | 5.3918 | d24 | air |  |
| 25 | infinity | 0.55 | 1.54437 / 70.51 |  |
| 26 | infinity | 0.4 | air |  |
| 27 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 28 | infinity | d28 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 7 | -5.2112 | 6.3347E-05 | -1.3742E-06 | 2.0994E-08 | -2.1938E-10 |
| 10 | -10 | 1.8903E-03 | -7.0975E-05 | 2.634E-06 | 3.383E-08 |
| 14 | -0.7028 | 1.1297E-04 | 1.9446E-05 | 6.7916E-07 | -1.0642E-08 |
| 21 | 1.5363 | 6.8503E-04 | -7.8123E-07 | 1.0665E-06 | -4.1646E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.76 | mm | 0.019 | printed | TABLE-US-00001 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.5999 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 10.895 | mm | 0.0436 | printed | TABLE-US-00001 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.5997 | mm | 0.006 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 13.6 | mm | 0.0544 | printed | TABLE-US-00001 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.5996 | mm | 0.0068 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number.
- **Doubtful values** `bf_1` (calculated 0.606631), `bf_2` (calculated 0.609605), `bf_3` (calculated
  0.61163): printed Bf 0.600 against paraxial 0.607-0.612 from the rounded table.
