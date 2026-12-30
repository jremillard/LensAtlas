# Zoom lens, 8 elements, 6.88 to 32.74 mm, f/3.5 to 4.65

- lens: US7450314B2/example-7
- source: US7450314B2
- example: Example 7, in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.88 to 32.74
- f_number: 3.5 to 4.65
- half_field_deg: 32.27 to 6.48
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 8 elements and 6 aspheric surfaces. The focal length is 6.88 to 32.74 mm at
f/3.5 to 4.65, with a half field of 32.27 to 6.48 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d6 | d10 | d14 | d16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 6.88 | 3.5 | 32.265 | 0.89 | 15.23 | 3.19 | 1.54 | 3.68 |
| 2 | 14.91 | 4.1 | 14.3 | 5.18 | 5.44 | 1.75 | 2.81 | 6.98 |
| 3 | 32.74 | 4.65 | 6.48 | 11.53 | 0.83 | 0.84 | 9.36 | 5.21 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 16.55 | 3.56 | 1.497 / 81.54 | element 1, asphere |
| 2 | -85.794 | d2 | air |  |
| 3 | -46.004 | 0.9 | 1.883 / 40.76 | element 2, asphere |
| 4 | 5.533 | 1.26 | air | asphere |
| 5 | 7.789 | 2.1 | 1.92286 / 20.88 | element 3 |
| 6 | 14.071 | d6 | air |  |
| 7 | infinity | 0.1 | air | stop |
| 8 | 5.974 | 3.2 | 1.77377 / 47.17 | element 4, asphere |
| 9 | -8.176 | 0.57 | 1.7552 / 27.51 | element 5 |
| 10 | 12.214 | d10 | air | asphere |
| 11 | 14.897 | 1.33 | 1.90366 / 31.31 | element 6 |
| 12 | -31.188 | 0.71 | air |  |
| 13 | -28.745 | 0.51 | 1.92286 / 20.88 | element 7 |
| 14 | 9.004 | d14 | air |  |
| 15 | 14.991 | 1.05 | 1.92286 / 20.88 | element 8, asphere |
| 16 | -88.443 | d16 | air |  |
| 17 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.6 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -0.181 | -8.57574E-06 | -7.82249E-08 | 0 | 0 |
| 3 | 0 | 1.10987E-05 | -4.9105E-06 | 1.60547E-07 | -1.66139E-09 |
| 4 | -0.493 | 9.91402E-05 | -1.69454E-05 | 6.83506E-07 | -1.01924E-08 |
| 8 | 0 | 2.43443E-04 | 1.43998E-05 | -7.11208E-07 | 2.68891E-08 |
| 10 | -3.524 | 1.99233E-03 | 6.32258E-05 | 6.8411E-06 | -2.47957E-07 |
| 15 | 0.492 | -9.12405E-05 | 4.85305E-06 | -1.68891E-07 | 1.70462E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.88 | mm | 0.0275 | printed | lens table of Example 7 in text.md |
| f_2 | focal length | position 2 | 14.91 | mm | 0.0596 | printed | lens table of Example 7 in text.md |
| f_3 | focal length | position 3 | 32.74 | mm | 0.131 | printed | lens table of Example 7 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
