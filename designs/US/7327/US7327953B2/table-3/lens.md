# Zoom lens, 11 elements, 6.88 to 19.78 mm, f/3.6 to 4.36

- lens: US7327953B2/table-3
- source: US7327953B2
- example: Table 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 19.78
- f_number: 3.6 to 4.36
- half_field_deg: 30.17 to 10.58
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Sony Corporation from the patent "Zoom lens and imaging device". It has 11 elements
and 5 aspheric surfaces. The focal length is 6.88 to 19.78 mm at f/3.6 to 4.36, with a half field of
30.17 to 10.58 degrees. The table gives 3 positions.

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
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d6 | d11 | d14 | d17 | d26 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.88 | 3.6 | 30.17 | 0.6 | 6.207 | 7.415 | 1.513 | 1.01643 |
| 2 | 11.76 | 3.8 | 17.74 | 4.048 | 2.759 | 4.719 | 4.209 | 1.0158 |
| 3 | 19.78 | 4.36 | 10.58 | 6.307 | 0.5 | 2.048 | 6.88 | 0.99428 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.596 | 0.8 | 1.92286 / 20.884 | element 1 |
| 2 | 11.833 | 1.55 | air |  |
| 3 | infinity | 10.34 | 1.84666 / 23.785 | prism, filter or cover glass |
| 4 | infinity | 0.3 | air |  |
| 5 | 13.176 | 2.001 | 1.76802 / 49.300 | element 2, asphere |
| 6 | -32.361 | d6 | air | asphere |
| 7 | 39.783 | 0.5 | 1.83500 / 42.984 | element 3 |
| 8 | 7.129 | 0.891 | air |  |
| 9 | -9.370 | 0.45 | 1.83500 / 42.984 | element 4 |
| 10 | 6.699 | 1.135 | 1.92286 / 20.884 | element 5 |
| 11 | 29.165 | d11 | air |  |
| 12 | 11.505 | 1.555 | 1.58313 / 59.460 | element 6, asphere |
| 13 | -10.840 | 1 | air | asphere |
| 14 | infinity | d14 | air | stop |
| 15 | 10.125 | 1.881 | 1.58313 / 59.460 | element 7, asphere |
| 16 | -8.255 | 0.54 | 1.84666 / 23.785 | element 8 |
| 17 | -14.464 | d17 | air |  |
| 18 | -103.537 | 0.5 | 1.84666 / 23.785 | element 9 |
| 19 | 4.674 | 1.253 | 1.48749 / 70.441 | element 10 |
| 20 | 8.681 | 2.908 | air |  |
| 21 | 11.886 | 1.597 | 1.84666 / 23.785 | element 11 |
| 22 | -76.923 | 2.553 | air |  |
| 23 | infinity | 1.7 | 1.51680 / 64.198 | prism, filter or cover glass |
| 24 | infinity | 1.12 | air |  |
| 25 | infinity | 0.5 | 1.51680 / 64.198 | prism, filter or cover glass |
| 26 | infinity | d26 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 5 | 0 | -1.13945E-04 | 1.80324E-06 | 3.87819E-08 | -5.01495E-09 |
| 6 | 0 | -7.47724E-05 | 4.83239E-06 | -1.23687E-07 | -1.91289E-09 |
| 12 | 0 | -6.2437E-04 | -9.16356E-05 | 8.95972E-06 | -1.04621E-06 |
| 13 | 0 | -2.67344E-04 | -5.8831E-05 | 4.21433E-06 | -6.97018E-07 |
| 15 | 0 | -3.19893E-04 | 4.08341E-05 | -6.78945E-06 | 3.78621E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 11.76 | mm | 0.047 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 19.78 | mm | 0.0791 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table at every position and real rays on the axis meet at the image
  plane.
- The table prints 5 for the last distance. The rays do not meet there at every position, so the
  paraxial focus is used here. The printed distance may be one of a cover glass, of one position
  only or of another focus setting.
