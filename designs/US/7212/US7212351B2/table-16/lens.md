# Zoom lens, 6 elements, 6.421 to 18.472 mm, f/3.069 to 5.436

- lens: US7212351B2/table-16
- source: US7212351B2
- example: Table 16, TABLE-US-00016 in text.md
- type: zoom lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.421 to 18.472
- f_number: 3.069 to 5.436
- half_field_deg: 32.2 to 11.05
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 6 elements and 4 aspheric surfaces. The focal length is 6.421 to 18.472 mm
at f/3.069 to 5.436, with a half field of 32.2 to 11.05 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d4 | d9 | d11 |
|---|---|---|---|---|---|---|
| 1 | 6.421 | 3.069 | 32.2 | 10.672 | 5.505 | 1.936 |
| 2 | 10.981 | 4.032 | 18.6 | 4.621 | 5.064 | 5.938 |
| 3 | 18.472 | 5.436 | 11.05 | 0.61 | 6.622 | 9.405 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -33.263 | 1 | 1.88300 / 40.76 | element 1 |
| 2 | 5.599 | 1.045 | air |  |
| 3 | 14.498 | 1.9 | 1.79491 / 25.63 | element 2 |
| 4 | -33.379 | d4 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.252 | 2.3 | 1.58913 / 61.14 | element 3, asphere |
| 7 | -11.529 | 0.7 | 1.90366 / 31.31 | element 4 |
| 8 | 19.276 | 2.4 | 1.49700 / 81.54 | element 5 |
| 9 | -17.629 | d9 | air | asphere |
| 10 | -11.470 | 1 | 1.69350 / 53.21 | element 6, asphere |
| 11 | -27.549 | d11 | air |  |
| 12 | infinity | 0.86 | 1.53996 / 59.45 | prism, filter or cover glass |
| 13 | infinity | 0.27 | air |  |
| 14 | infinity | 0.5 | 1.51633 / 64.14 | prism, filter or cover glass |
| 15 | infinity | 0.68 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 4 | 0 | -4.994E-04 | -2.5928E-05 | 1.7005E-06 | -1.0924E-07 |
| 6 | 0 | -2.9274E-04 | 9.8595E-06 | 5.8581E-07 | 0 |
| 9 | 0 | 3.4083E-03 | 3.1904E-04 | -3.6228E-05 | 7.8849E-06 |
| 10 | -9 | -8.7688E-04 | 1.2335E-04 | -3.0872E-05 | 2.5343E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.421 | mm | 0.0257 | printed | TABLE-US-00016 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.68 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_2 | focal length | position 2 | 10.981 | mm | 0.0439 | printed | TABLE-US-00016 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.68 | mm | 0.006 | printed | TABLE-US-00016 or the text next to it |
| f_3 | focal length | position 3 | 18.472 | mm | 0.0739 | printed | TABLE-US-00016 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.68 | mm | 0.00924 | printed | TABLE-US-00016 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The printed angle is the full field; half of it is given here.
