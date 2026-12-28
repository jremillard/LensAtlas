# Zoom lens, 9 elements, 6.48 to 24.77 mm, f/3.03 to 6.99

- lens: US7502172B2/example-14
- source: US7502172B2
- example: Example 14, TABLE-US-00040 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 6.48 to 24.77
- f_number: 3.03 to 6.99
- half_field_deg: 31.27 to 8.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom optical system and image taking apparatus
using the same". It has 9 elements and 6 aspheric surfaces. The focal length is 6.48 to 24.77 mm at
f/3.03 to 6.99, with a half field of 31.27 to 8.29 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d2 | d11 | d13 |
|---|---|---|---|---|---|---|
| 1 | 6.48 | 3.03 | 31.265 | 14.54 | 2.65 | 2.68 |
| 2 | 12.41 | 4.32 | 15.58 | 5.72 | 7.54 | 2.48 |
| 3 | 24.77 | 6.99 | 8.29 | 0.85 | 17.12 | 1.97 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -11.066 | 0.9 | 1.49585 / 81.29 | element 1, asphere |
| 2 | 47.944 | d2 | air | asphere |
| 3 | 4.456 | 0.75 | 1.8061 / 40.92 | element 2, asphere |
| 4 | 4.735 | 0.01 | 1.56384 / 60.67 | element 3 |
| 5 | 4.735 | 1.33 | 1.788 / 47.37 | element 4 |
| 6 | -25.24 | 0.1 | air | asphere |
| 7 | infinity | 0.2 | air | stop |
| 8 | 18.892 | 0.93 | 1.788 / 47.37 | element 5 |
| 9 | 34.093 | 0.01 | 1.56384 / 60.67 | element 6 |
| 10 | 34.093 | 0.5 | 1.80518 / 25.42 | element 7 |
| 11 | 3.34 | d11 | air |  |
| 12 | -32.885 | 2.45 | 1.52542 / 55.78 | element 8 |
| 13 | -6.702 | d13 | air | asphere |
| 14 | -61.572 | 1 | 1.52542 / 55.78 | element 9, asphere |
| 15 | -11.075 | 0.13 | air |  |
| 16 | infinity | 0.4 | 1.54771 / 62.84 |  |
| 17 | infinity | 0.2 | air |  |
| 18 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 19 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -7.418 | -2.17928E-05 | -2.42677E-05 | 3.80713E-07 | 3.98078E-10 |
| 2 | 11.889 | 3.69338E-04 | -4.19483E-05 | 5.64048E-07 | 3.51294E-09 |
| 3 | 0.337 | -9.33621E-04 | 3.63258E-05 | 0 | 0 |
| 6 | 6.161 | 2.00672E-03 | 1.31617E-04 | 0 | 0 |
| 13 | -0.776 | -8.44178E-04 | 3.51523E-05 | 6.30475E-07 | -2.93577E-08 |
| 14 | 195.474 | -6.69998E-03 | 3.95455E-04 | -6.06401E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 6.48 | mm | 0.0259 | printed | TABLE-US-00040 or the text next to it |
| f_2 | focal length | position 2 | 12.41 | mm | 0.0496 | printed | TABLE-US-00040 or the text next to it |
| f_3 | focal length | position 3 | 24.77 | mm | 0.0991 | printed | TABLE-US-00040 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
