# Zoom lens, 7 elements, 6.72 to 32.86 mm, f/2.8 to 5

- lens: US7764439B2/lens-table-2
- source: US7764439B2
- example: Lens table 2, in text.md
- type: zoom lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.72 to 32.86
- f_number: 2.8 to 5
- half_field_deg: 32.375 to 6.465
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 7 elements and 6 aspheric surfaces. The focal length is 6.72 to 32.86 mm at
f/2.8 to 5, with a half field of 32.375 to 6.465 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d6 | d12 | d14 |
|---|---|---|---|---|---|---|---|
| 1 | 6.72 | 2.8 | 32.375 | 1.01 | 10.05 | 2.3 | 3.98 |
| 2 | 10.1 | 3.18 | 20.48 | 3.01 | 6.77 | 3.01 | 5.22 |
| 3 | 14.95 | 3.62 | 13.855 | 4.9 | 4.3 | 4.26 | 6.5 |
| 4 | 22.07 | 4.17 | 9.465 | 7.02 | 2.76 | 8.47 | 5.95 |
| 5 | 32.86 | 5 | 6.465 | 8.36 | 1 | 13.69 | 6.11 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.417 | 3 | 1.497 / 81.54 | element 1, asphere |
| 2 | -22.1 | d2 | air | asphere |
| 3 | -9.247 | 0.9 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 6.052 | 0.94 | air | asphere |
| 5 | 7.836 | 1.8 | 1.92286 / 18.9 | element 3 |
| 6 | 16.764 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 4.572 | 3.9 | 1.72916 / 54.68 | element 4 |
| 9 | -14.332 | 0.9 | 1.84666 / 23.78 | element 5 |
| 10 | 12.814 | 0.7 | air | asphere |
| 11 | 26.959 | 1.02 | 1.84666 / 23.78 | element 6 |
| 12 | 14.999 | d12 | air |  |
| 13 | 11.941 | 1.9 | 1.84666 / 23.78 | element 7, asphere |
| 14 | 28.471 | d14 | air |  |
| 15 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 16 | infinity | 0.5 | air |  |
| 17 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 4.1 | 3.82385E-05 | -1.7791E-06 | 5.04624E-08 | -6.87111E-10 | 0 |
| 2 | -11.082 | 1.87893E-05 | -6.86108E-07 | 2.91543E-08 | -4.86383E-10 | 0 |
| 3 | -16.614 | -4.34117E-04 | -9.15619E-06 | 1.71947E-06 | -5.96164E-08 | 6.34755E-10 |
| 4 | -0.771 | 2.02655E-03 | -1.76117E-04 | 1.00471E-05 | -2.01162E-07 | -1.41873E-09 |
| 10 | 0.453 | 3.65177E-03 | 1.05456E-04 | 2.85132E-05 | 3.05422E-06 | 0 |
| 13 | 0.146 | -5.24908E-05 | 2.38424E-06 | -9.36868E-08 | 1.71014E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.72 | mm | 0.0269 | printed | lens table of Lens table 2 in text.md |
| f_2 | focal length | position 2 | 10.1 | mm | 0.0404 | printed | lens table of Lens table 2 in text.md |
| f_3 | focal length | position 3 | 14.95 | mm | 0.0598 | printed | lens table of Lens table 2 in text.md |
| f_4 | focal length | position 4 | 22.07 | mm | 0.0883 | printed | lens table of Lens table 2 in text.md |
| f_5 | focal length | position 5 | 32.86 | mm | 0.131 | printed | lens table of Lens table 2 in text.md |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.6 | mm | 0.03 | printed | lens table of Lens table 2 in text.md |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.6 | mm | 0.03 | printed | lens table of Lens table 2 in text.md |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.6 | mm | 0.03 | printed | lens table of Lens table 2 in text.md |
| bf_4 | paraxial focus from the last surface of the table | position 4 | 0.6 | mm | 0.03 | printed | lens table of Lens table 2 in text.md |
| bf_5 | paraxial focus from the last surface of the table | position 5 | 0.6 | mm | 0.038 | printed | lens table of Lens table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The positions were added in the second check: the printed focal length follows from the spaces at
  each of them.
