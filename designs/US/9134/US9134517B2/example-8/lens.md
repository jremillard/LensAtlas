# Zoom lens, 13 elements, 14.72 to 100.99 mm, f/3.72 to 5.75

- lens: US9134517B2/example-8
- source: US9134517B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 14.72 to 100.99
- f_number: 3.72 to 5.75
- half_field_deg: 41.38 to 6.07
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 13 elements and 5 aspheric surfaces. The focal length is 14.72 to 100.99 mm at f/3.72
to 5.75, with a half field of 41.38 to 6.07 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d14 | d20 | d24 |
|---|---|---|---|---|---|---|---|
| 1 | 14.72 | 3.72 | 41.375 | 0.5 | 27.54 | 3.5 | 4.1 |
| 2 | 38.56 | 5.22 | 15.835 | 12.55 | 10.82 | 7.06 | 14.29 |
| 3 | 100.99 | 5.75 | 6.065 | 33.02 | 1.5 | 9.67 | 14.96 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 70 | 2.1 | 1.80518 / 25.42 | element 1 |
| 2 | 44.18 | 0.2 | air |  |
| 3 | 45.003 | 4.21 | 1.497 / 81.61 | element 2 |
| 4 | 263.429 | 0.15 | air |  |
| 5 | 41.819 | 3.84 | 1.61881 / 63.85 | element 3 |
| 6 | 193.548 | d6 | air |  |
| 7 | 92.165 | 0.9 | 1.91082 / 35.25 | element 4 |
| 8 | 13.438 | 5.06 | air |  |
| 9 | -30.582 | 1 | 1.85135 / 40.1 | element 5, asphere |
| 10 | 193.611 | 0.64 | air | asphere |
| 11 | 39.445 | 2.78 | 1.94595 / 17.98 | element 6 |
| 12 | -62.827 | 1.39 | air |  |
| 13 | -22.308 | 0.9 | 1.883 / 40.76 | element 7 |
| 14 | -50.34 | d14 | air |  |
| 15 | infinity | 1 | air | stop |
| 16 | 12.757 | 3.69 | 1.58313 / 59.38 | element 8, asphere |
| 17 | -54.689 | 2.63 | air | asphere |
| 18 | 29.232 | 0.9 | 1.90366 / 31.32 | element 9 |
| 19 | 8.814 | 4.31 | 1.51823 / 58.9 | element 10 |
| 20 | -19.86 | d20 | air |  |
| 21 | 52.043 | 1 | 1.6968 / 55.53 | element 11 |
| 22 | 14.546 | 2 | air |  |
| 23 | -36.05 | 1 | 1.52542 / 55.78 | element 12, asphere |
| 24 | 35.15 | d24 | air |  |
| 25 | 192.208 | 4.65 | 1.497 / 81.61 | element 13 |
| 26 | -22.536 | 12.84 | air |  |
| 27 | infinity | 2.66 | 1.51633 / 64.14 |  |
| 28 | infinity | 1 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 9 | -0.754 | -1.41359E-05 | -8.94723E-08 | 1.52539E-09 | 0 |
| 10 | 0 | -1.24592E-05 | -6.29341E-08 | 1.66805E-09 | 0 |
| 16 | -1.072 | 3.33779E-05 | 3.2609E-07 | 7.26265E-11 | 0 |
| 17 | 0 | 8.03146E-05 | 1.081676E-07 | -8.234206E-10 | -3.11297E-12 |
| 23 | 0 | -4.36405E-05 | 7.30537E-08 | 5.12113E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 14.72 | mm | 0.0589 | printed | TABLE-US-00008 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.375 deg, position 1 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 38.56 | mm | 0.154 | printed | TABLE-US-00008 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 15.835 deg, position 2 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 100.99 | mm | 0.404 | printed | TABLE-US-00008 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 6.065 deg, position 3 | 11.15 | mm | 0.223 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
