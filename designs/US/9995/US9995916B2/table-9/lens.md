# Zoom lens, 14 elements, 4.43 to 158.56 mm, f/1.6 to 4.9

- lens: US9995916B2/table-9
- source: US9995916B2
- example: Table 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.43 to 158.56
- f_number: 1.6 to 4.9
- half_field_deg: 38.19 to 1.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by TAMRON CO., LTD. from the patent "Variable magnification optical system and image
pickup apparatus". It has 14 elements and 7 aspheric surfaces. The focal length is 4.43 to 158.56 mm
at f/1.6 to 4.9, with a half field of 38.19 to 1.13 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not marked. Surface 15 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d7 | d14 | d17 | d19 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.43 | 1.6 | 38.19 | 0.607 | 27.9 | 1.427 | 15.839 | 11.824 |
| 2 | 27.32 | 2.4 | 6.63 | 17.712 | 10.796 | 3.708 | 3.408 | 21.974 |
| 3 | 158.56 | 4.9 | 1.13 | 26.4 | 2.108 | 24.38 | 3.283 | 1.4263 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 102.452 | 1 | 2.001 / 29.13 | element 1 |
| 2 | 34.323 | 6.332 | 1.497 / 81.61 | element 2 |
| 3 | -231.55 | 0.15 | air |  |
| 4 | 37.522 | 4.577 | 1.497 / 81.61 | element 3 |
| 5 | 651.705 | 0.15 | air |  |
| 6 | 39.831 | 3.604 | 1.83481 / 42.72 | element 4 |
| 7 | 163.16 | d7 | air |  |
| 8 | 66.725 | 0.7 | 2.001 / 29.13 | element 5 |
| 9 | 9.418 | 3.056 | air |  |
| 10 | -13.25 | 0.5 | 1.881 / 40.14 | element 6 |
| 11 | 52.567 | 2.513 | 1.95906 / 17.47 | element 7 |
| 12 | -12.025 | 0.1 | air |  |
| 13 | -9.256 | 0.5 | 1.85135 / 40.1 | element 8, asphere |
| 14 | -69.006 | d14 | air | asphere |
| 15 | infinity | 0.5 | air | stop |
| 16 | 12.352 | 4.041 | 1.4971 / 81.56 | element 9, asphere |
| 17 | -25.189 | d17 | air | asphere |
| 18 | 52.381 | 0.7 | 1.8042 / 46.5 | element 10 |
| 19 | 13.359 | d19 | air |  |
| 20 | 13.952 | 5.027 | 1.4971 / 81.56 | element 11, asphere |
| 21 | -13.077 | 0.6 | 2.00069 / 25.46 | element 12 |
| 22 | -16.52 | d22 | air |  |
| 23 | 178.875 | 0.5 | 2.00069 / 25.46 | element 13 |
| 24 | 14.477 | 0.218 | air |  |
| 25 | 12.079 | 1.609 | 1.53116 / 56.04 | element 14, asphere |
| 26 | -32.513 | 1.6 | air | asphere |
| 27 | infinity | 0.8 | 1.51633 / 64.14 |  |
| 28 | infinity | 3.3 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 13 | -3.4922 | 5.6566E-04 | -3.1054E-05 | 5.6896E-07 | -5.3448E-09 |
| 14 | 0 | 9.9834E-04 | -3.6231E-05 | 7.063E-07 | -7.4087E-09 |
| 16 | -0.1221 | -3.1324E-05 | -1.8748E-07 | 1.715E-09 | -1.7996E-12 |
| 17 | -0.0212 | 8.1301E-05 | 5.7579E-08 | -1.4894E-09 | 1.9041E-11 |
| 20 | -0.1 | -7.1098E-05 | -9.5703E-08 | -4.8624E-09 | 2.9219E-11 |
| 25 | -19.286 | 2.6629E-04 | -6.007E-05 | 4.062E-06 | -2.1126E-08 |
| 26 | -9.9086 | -4.187E-04 | -3.9371E-05 | 4.7395E-06 | -4.4563E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.43 | mm | 0.0177 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 27.32 | mm | 0.109 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 158.56 | mm | 0.634 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
