# Zoom lens, 11 elements, 6.06 to 18.79 mm, f/1.88 to 2.52

- lens: US8325423B2/example-3
- source: US8325423B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 18.79
- f_number: 1.88 to 2.52
- half_field_deg: 38.99 to 13.77
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.06 to 18.79 mm at
f/1.88 to 2.52, with a half field of 38.99 to 13.77 degrees. The table gives 5 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d3 | d9 | d19 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 6.06 | 1.88 | 38.995 | 0.73 | 20.29 | 5.89 | 3.5 |
| 2 | 12.73 | 2.24 | 19.89 | 8.38 | 6.35 | 9.55 | 5.48 |
| 3 | 23.49 | 2.7 | 10.92 | 16.98 | 1.47 | 16.2 | 5 |
| 4 | 8.18 | 2 | 29.805 | 3.59 | 13.32 | 6.82 | 4.42 |
| 5 | 18.79 | 2.52 | 13.765 | 12.88 | 2.16 | 13.36 | 6.16 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 37.516 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 28.269 | 3.65 | 1.816 / 46.62 | element 2 |
| 3 | 308.051 | d3 | air |  |
| 4 | 85.041 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.923 | 4.16 | air |  |
| 6 | -199.432 | 1 | 1.59201 / 67.02 | element 4, asphere |
| 7 | 14.964 | 2.3 | air | asphere |
| 8 | 20.381 | 2.02 | 1.92286 / 20.88 | element 5 |
| 9 | 76.402 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 13.68 | 2.11 | 1.85135 / 40.1 | element 6, asphere |
| 12 | -448.191 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 8.472 | 2.34 | 1.6516 / 58.55 | element 7 |
| 15 | 25.86 | 0.7 | 1.74077 / 27.79 | element 8 |
| 16 | 6.299 | 1.87 | air |  |
| 17 | -39.809 | 0.7 | 1.78472 / 25.68 | element 9 |
| 18 | 15.491 | 2.6 | 1.58313 / 59.38 | element 10 |
| 19 | -12.041 | d19 | air | asphere |
| 20 | 11.431 | 2.8 | 1.497 / 81.54 | element 11, asphere |
| 21 | 83.333 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.02 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.83861E-04 | -4.87899E-06 | 5.56765E-08 | -4.48996E-10 |
| 7 | 0 | 8.73933E-05 | -5.31729E-06 | 3.79977E-08 | -2.41882E-10 |
| 11 | 0 | 2.0687E-05 | 1.0676E-07 | 0 | 0 |
| 12 | 0 | 1.05879E-04 | 0 | 0 | 0 |
| 19 | 0 | 2.54312E-05 | 2.25398E-08 | 0 | 0 |
| 20 | 0 | -2.05812E-05 | 0 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 12.73 | mm | 0.0509 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 23.49 | mm | 0.094 | printed | TABLE-US-00003 or the text next to it |
| f_4 | focal length | position 4 | 8.18 | mm | 0.0327 | printed | TABLE-US-00003 or the text next to it |
| f_5 | focal length | position 5 | 18.79 | mm | 0.0752 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
