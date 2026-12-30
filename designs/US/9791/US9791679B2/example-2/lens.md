# Projection zoom lens, 16 elements, 15 to 19.5 mm, f/2.7

- lens: US9791679B2/example-2
- source: US9791679B2
- example: Example 2, in text.md
- type: projection lens
- elements: 16
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 2
- object: finite
- focal_length_mm: 15 to 19.5
- f_number: 2.7
- half_field_deg: 41.9 to 34.7
- wavelength_um: 0.5876
- reading: AI

## Description

A projection zoom lens by Canon from the patent "Imaging optical system for forming high-definition
image and image projection apparatus having the same". It has 16 elements with 3 aspheric surfaces.
The focal length is 15 to 19.5 mm at f/2.7, with a half field of 41.9 to 34.7 degrees. The table
gives 2 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Refractive index is at the d line (587.6 nm), and so is the Abbe number.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- The object distance from surface 1 changes: see the table.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d8 | d11 | d13 | d15 | d16 | d19 | d22 | d27 | object distance |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 15 | 2.7 | 41.9 | 8.991 | 5.1874 | 77.917 | 2 | 14.948 | 3.676 | 7.159 | 3.269 | 1.6 | 1386 |
| 2 | 19.5 | 2.7 | 34.7 | 8.991 | 5.1874 | 46.127 | 11.294 | 27.169 | 1.5 | 2.078 | 3.112 | 19.289 | 1386 |

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 244.623 | 4.3 | 1.651 / 56.16 | asphere |
| 2 | 47.632 | 12.98 | air |  |
| 3 | 77.905 | 2.6 | 1.7725 / 49.60 | asphere |
| 4 | 29.1 | 13.91 | air |  |
| 5 | -50.549 | 2 | 1.497 / 81.54 |  |
| 6 | 77.784 | d6 | air |  |
| 7 | 377.212 | 2 | 1.744 / 44.79 |  |
| 8 | 120.969 | d8 | air | asphere |
| 9 | 107.756 | 2.3 | 1.92286 / 20.88 |  |
| 10 | 60.874 | 12 | 1.72047 / 34.71 |  |
| 11 | -62.683 | d11 | air |  |
| 12 | 59.671 | 5 | 1.48749 / 70.24 |  |
| 13 | 170.902 | d13 | air |  |
| 14 | 92.491 | 4 | 1.8081 / 22.76 |  |
| 15 | 920.325 | d15 | air |  |
| 16 | infinity | d16 | air | stop |
| 17 | 206.783 | 3.9 | 1.51633 / 64.14 |  |
| 18 | -47.474 | 1.3 | 1.90366 / 31.31 |  |
| 19 | -103.642 | d19 | air |  |
| 20 | 608.587 | 1.2 | 1.90366 / 31.31 |  |
| 21 | 26.697 | 6.2 | 1.51633 / 64.14 |  |
| 22 | -48.214 | d22 | air |  |
| 23 | -27.024 | 1.3 | 1.90366 / 31.31 |  |
| 24 | 70.919 | 5.7 | 1.53775 / 74.70 |  |
| 25 | -53.515 | 1 | air |  |
| 26 | 175.815 | 8.4 | 1.497 / 81.54 |  |
| 27 | -31.348 | d27 | air |  |
| 28 | 116.02 | 5 | 1.92286 / 20.88 |  |
| 29 | -169.373 | 3.4 | air |  |
| 30 | infinity | 36 | 1.51633 / 64.14 | plane plate |
| 31 | infinity | 2 | air |  |
| 32 | infinity | 18 | 1.80518 / 25.43 | plane plate |
| 33 | infinity | 6.32 | air |  |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 1 | 0 | 5.5846E-06 | -3.7134E-09 | 3.2427E-12 | -1.6355E-15 | 4.844E-19 |
| 3 | 0 | -6.0973E-06 | 3.2008E-09 | 2.1023E-12 | -7.6396E-15 | 5.3378E-18 |
| 8 | 0 | -5.9828E-07 | 2.0009E-10 | 5.5788E-13 | -2.3927E-15 | 2.368E-18 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 15 | mm | 0.06 | printed | Table 2 |
| f_2 | focal length | position 2 | 19.5 | mm | 0.078 | printed | Table 2 |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by an AI from the text of the patent and traced before it was taken.
