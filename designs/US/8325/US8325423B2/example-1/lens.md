# Zoom lens, 11 elements, 6.06 to 18.76 mm, f/1.85 to 2.39

- lens: US8325423B2/example-1
- source: US8325423B2
- example: Numerical Example 1, TABLE-US-00001 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 6.06 to 18.76
- f_number: 1.85 to 2.39
- half_field_deg: 39.2 to 13.75
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens system and image pickup apparatus
using the same". It has 11 elements and 6 aspheric surfaces. The focal length is 6.06 to 18.76 mm at
f/1.85 to 2.39, with a half field of 39.2 to 13.75 degrees. The table gives 5 positions.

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
| 1 | 6.06 | 1.85 | 39.205 | 0.3 | 21.11 | 3 | 5.17 |
| 2 | 12.72 | 2.19 | 19.98 | 7.62 | 6.5 | 6.15 | 6.82 |
| 3 | 23.5 | 2.54 | 10.975 | 16.02 | 1.1 | 11.72 | 6.1 |
| 4 | 8.22 | 1.97 | 29.915 | 2.82 | 13.63 | 3.96 | 5.94 |
| 5 | 18.76 | 2.39 | 13.75 | 12.89 | 2.44 | 8.9 | 7.03 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.407 | 1 | 1.94595 / 17.98 | element 1 |
| 2 | 24.711 | 3.71 | 1.816 / 46.62 | element 2 |
| 3 | 181.957 | d3 | air |  |
| 4 | 62.535 | 1 | 1.883 / 40.76 | element 3 |
| 5 | 8.539 | 4.99 | air |  |
| 6 | -35.795 | 0.8 | 1.58313 / 59.38 | element 4, asphere |
| 7 | 15.195 | 1.4 | air | asphere |
| 8 | 23.234 | 2.08 | 2.00069 / 25.46 | element 5 |
| 9 | -202.836 | d9 | air |  |
| 10 | infinity | 0.5 | air | stop |
| 11 | 11.02 | 2.44 | 1.58313 / 59.38 | element 6, asphere |
| 12 | -53.044 | 0 | air | asphere |
| 13 | infinity | 0.1 | air |  |
| 14 | 9.183 | 2.4 | 1.801 / 34.97 | element 7 |
| 15 | 17.413 | 0.7 | 1.80518 / 25.42 | element 8 |
| 16 | 6.265 | 1.8 | air |  |
| 17 | -40.899 | 0.7 | 1.69895 / 30.13 | element 9 |
| 18 | 12.775 | 2.64 | 1.497 / 81.61 | element 10 |
| 19 | -10.249 | d19 | air | asphere |
| 20 | 12.126 | 2.49 | 1.497 / 81.54 | element 11, asphere |
| 21 | 63.255 | d21 | air |  |
| 22 | infinity | 0.5 | 1.54771 / 62.84 |  |
| 23 | infinity | 0.5 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 1.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 8.82324E-05 | -3.16588E-06 | 3.95523E-08 | -3.06841E-10 |
| 7 | 0 | -2.34654E-05 | -3.4052E-06 | 3.18367E-08 | -1.86747E-10 |
| 11 | 0 | -5.09661E-05 | -4.13815E-08 | -5.03716E-09 | 0 |
| 12 | 0 | 1.14214E-04 | 8.07123E-08 | 0 | 0 |
| 19 | 0 | -8.26476E-06 | 3.14592E-07 | -8.73717E-08 | 0 |
| 20 | 0 | -2.99323E-05 | 2.94977E-08 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.06 | mm | 0.0242 | printed | TABLE-US-00001 or the text next to it |
| f_2 | focal length | position 2 | 12.72 | mm | 0.0509 | printed | TABLE-US-00001 or the text next to it |
| f_3 | focal length | position 3 | 23.5 | mm | 0.094 | printed | TABLE-US-00001 or the text next to it |
| f_4 | focal length | position 4 | 8.22 | mm | 0.0329 | printed | TABLE-US-00001 or the text next to it |
| f_5 | focal length | position 5 | 18.76 | mm | 0.075 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: aspheric terms.
- A6 of surface 19 is printed as 'A63.14592e-07='; it is read as A6 = 3.14592e-07.
