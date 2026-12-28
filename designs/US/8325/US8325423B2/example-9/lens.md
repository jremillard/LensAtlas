# Zoom lens, 11 elements, 6.05 to 18.74 mm, f/1.85 to 2.38

- lens: US8325423B2/example-9
- source: US8325423B2
- example: Numerical Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.05 to 18.74
- f_number: 1.85 to 2.38
- half_field_deg: 39.21 to 13.82
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.05 to 18.74 mm at
f/1.85 to 2.38, with a half field of 39.21 to 13.82 degrees. The table gives 5 positions.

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
| 1 | 6.05 | 1.85 | 39.21 | 0.3 | 21.11 | 3.36 | 4.53 |
| 2 | 12.7 | 2.18 | 20.115 | 7.24 | 5.99 | 6.66 | 6.06 |
| 3 | 23.47 | 2.56 | 10.975 | 15.77 | 1.08 | 12.64 | 4.73 |
| 4 | 8.22 | 1.97 | 29.96 | 2.81 | 13.46 | 4.37 | 5.22 |
| 5 | 18.74 | 2.38 | 13.825 | 12.6 | 2.06 | 9.55 | 6.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 31.634 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.337 | 3.7 | 1.816 / 46.62 | element 2 |
| 3 | 169.931 | d3 | air |  |
| 4 | 71.4 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.713 | 4.86 | air |  |
| 6 | -49.021 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 13.893 | 1.48 | air | asphere |
| 8 | 22.967 | 2.1 | 2.00069 / 25.46 | element 5 |
| 9 | -221.415 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 12.253 | 2.1 | 1.7432 / 49.34 | element 6, asphere |
| 12 | -277.973 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 8.188 | 2.34 | 1.64 / 60.08 | element 7 |
| 15 | 17.842 | 0.7 | 1.74 / 28.3 | element 8 |
| 16 | 6.012 | 2.18 | air |  |
| 17 | -38.264 | 0.7 | 1.72825 / 28.46 | element 9 |
| 18 | 12.558 | 2.56 | 1.58313 / 59.38 | element 10 |
| 19 | -12.311 | d19 | air | asphere |
| 20 | 11.747 | 2.67 | 1.497 / 81.54 | element 11, asphere |
| 21 | 95.158 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.97 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 1.25719E-05 | -1.15184E-06 | 1.25233E-08 | -1.37009E-10 |
| 7 | 0 | -1.19585E-04 | -1.40665E-06 | 5.70135E-09 | -5.5958E-11 |
| 11 | 0 | 5.20165E-06 | -4.97308E-07 | -2.78846E-09 | 0 |
| 12 | 0 | 1.03347E-04 | -6.4925E-07 | 0 | 0 |
| 19 | 0 | 3.3815E-05 | -4.08974E-07 | 9.72395E-10 | 0 |
| 20 | 0 | -2.09352E-05 | 5.82527E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.05 | mm | 0.0242 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 12.7 | mm | 0.051 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 23.47 | mm | 0.0939 | printed | TABLE-US-00009 or the text next to it |
| f_4 | focal length | position 4 | 8.22 | mm | 0.0329 | printed | TABLE-US-00009 or the text next to it |
| f_5 | focal length | position 5 | 18.74 | mm | 0.075 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
