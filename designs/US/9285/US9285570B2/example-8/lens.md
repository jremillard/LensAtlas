# Zoom lens, 8 elements, 5.02 to 19.28 mm, f/2.03 to 3.04

- lens: US9285570B2/example-8
- source: US9285570B2
- example: Example 8, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 8
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.02 to 19.28
- f_number: 2.03 to 3.04
- half_field_deg: 38.32 to 11.23
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens and image pickup apparatus using the
same". It has 8 elements and 3 aspheric surfaces. The focal length is 5.02 to 19.28 mm at f/2.03 to
3.04, with a half field of 38.32 to 11.23 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 9.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d2 | d8 | d14 | d16 |
|---|---|---|---|---|---|---|---|
| 1 | 5.02 | 2.03 | 38.32 | 0.3 | 18.6 | 5.59 | 3.39 |
| 2 | 9.74 | 2.44 | 21.83 | 5.3 | 7.84 | 6.85 | 5.68 |
| 3 | 19.28 | 3.04 | 11.23 | 11.83 | 1.44 | 9.36 | 9.19 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.414 | 2 | 1.497 / 81.54 | element 1 |
| 2 | -97.605 | d2 | air |  |
| 3 | 313.814 | 0.4 | 1.883 / 40.76 | element 2 |
| 4 | 7.277 | 3.1 | air |  |
| 5 | -23.619 | 0.4 | 1.883 / 40.76 | element 3 |
| 6 | 2994.422 | 0.2 | air |  |
| 7 | 17.053 | 1.45 | 1.92286 / 18.9 | element 4 |
| 8 | 130.798 | d8 | air |  |
| 9 | infinity | 0.1 | air | stop |
| 10 | 7.22 | 1.94 | 1.58313 / 59.38 | element 5, asphere |
| 11 | -28.414 | 0.5 | air | asphere |
| 12 | 7.159 | 1.7 | 1.883 / 40.76 | element 6 |
| 13 | 24.199 | 0.4 | 1.8081 / 22.76 | element 7 |
| 14 | 4.288 | d14 | air |  |
| 15 | 10.186 | 1.6 | 1.52542 / 55.78 | element 8, asphere |
| 16 | 90 | d16 | air |  |
| 17 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 18 | infinity | 0.5 | air |  |
| 19 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 20 | infinity | 0.5 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 10 | 0 | -3.37324E-04 | 3.49675E-07 | -2.71205E-07 |
| 11 | 0 | 8.31355E-05 | 1.91057E-06 | -1.87205E-07 |
| 15 | 0 | -1.64352E-04 | 1.02631E-06 | 1.53888E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.02 | mm | 0.0201 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 9.74 | mm | 0.039 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 19.28 | mm | 0.0771 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
