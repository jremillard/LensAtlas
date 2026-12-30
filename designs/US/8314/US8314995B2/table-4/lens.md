# Zoom lens, 6 elements, 2.95 to 11.39 mm, f/3.2 to 6.3

- lens: US8314995B2/table-4
- source: US8314995B2
- example: Table 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 2.95 to 11.39
- f_number: 3.2 to 6.3
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Hoya Corporation from the patent "Variable power optical system and imaging
apparatus". It has 6 elements and 9 aspheric surfaces. The focal length is 2.95 to 11.39 mm at f/3.2
to 6.3. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9. The text puts it between the first and the second lens group, and it moves with
  the second.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d8 | d12 | d14 |
|---|---|---|---|---|---|---|
| 1 | 2.95 | 3.2 | 43.6 | 10.88 | 2 | 2.77 |
| 2 | 5.8 | 4.7 | 22.1 | 5.391 | 8.563 | 1.696 |
| 3 | 11.39 | 6.3 | 11.5 | 0.199 | 0.989 | 14.463 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.920 | 0.5 | 1.77250 / 49.62 | element 1, asphere |
| 2 | 3.662 | 1.604 | air | asphere |
| 3 | infinity | 5 | 1.74400 / 44.9 | prism, filter or cover glass |
| 4 | infinity | 0.1 | air |  |
| 5 | -45.320 | 0.5 | 1.69680 / 55.46 | element 2 |
| 6 | 7.172 | 0.05 | air |  |
| 7 | 6.270 | 1.228 | 1.60641 / 27.21 | element 3 |
| 8 | 173.378 | d8 | air | asphere |
| 9 | 4.261 | 2.951 | 1.49700 / 81.61 | element 4, asphere |
| 10 | -5.481 | 0.738 | air | asphere |
| 11 | 40.381 | 0.555 | 1.60641 / 27.21 | element 5, asphere |
| 12 | 4.664 | d12 | air | asphere |
| 13 | infinity | 1.026 | 1.54358 / 55.71 | element 6, asphere |
| 14 | -13.486 | d14 | air | asphere |
| 15 | infinity | 4 | 1.74400 / 44.9 | prism, filter or cover glass |
| 16 | infinity | 0.2 | air |  |
| 17 | infinity | 0.5 | 1.51680 / 64.2 | prism, filter or cover glass |
| 18 | infinity | 0.2 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 2.8425E-03 | -2.7013E-04 | 4.9873E-06 | 0 |
| 2 | 0 | 2.7725E-03 | -1.4302E-04 | -3.7984E-05 | 0 |
| 8 | 0 | -2.5452E-04 | -7.3739E-06 | 6.9607E-06 | -1.2672E-08 |
| 9 | 0 | -1.5592E-03 | -3.8011E-04 | 1.7849E-05 | -1.2437E-05 |
| 10 | 0 | 4.1708E-03 | -2.8085E-03 | 4.1006E-04 | -3.0827E-05 |
| 11 | 0 | 6.976E-04 | -6.4036E-03 | 1.0621E-03 | -5.3964E-05 |
| 12 | 0 | -9.6122E-05 | -4.336E-03 | 9.1194E-04 | -4.6606E-05 |
| 13 | 0 | -2.6258E-03 | 4.8003E-04 | -1.1786E-04 | 5.9884E-06 |
| 14 | 0 | -2.3044E-03 | 2.4073E-04 | -5.5911E-05 | 1.5908E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 2.95 | mm | 0.0118 | printed | TABLE-US-00004 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.2 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.8 | mm | 0.0232 | printed | TABLE-US-00004 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.2 | mm | 0.006 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 11.39 | mm | 0.0456 | printed | TABLE-US-00004 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.2 | mm | 0.0088 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
