# Zoom lens, 11 elements, 4.52 to 69.3 mm, f/2.86 to 6.13

- lens: US8416505B2/example-3
- source: US8416505B2
- example: Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.52 to 69.3
- f_number: 2.86 to 6.13
- half_field_deg: 41.2 to 3.15
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.52 to 69.3 mm at f/2.86 to
6.13, with a half field of 41.2 to 3.15 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 12.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.52 | 2.86 | 41.2 | 0.46 | 15.4 | 3.41 | 0.76 | 1.2 | 0.59 |
| 2 | 13.27 | 4.51 | 15.57 | 7.5 | 7.53 | 3.67 | 6.25 | 1.8 | 0.56 |
| 3 | 69.3 | 6.13 | 3.155 | 21.62 | 0.54 | 4.05 | 11.07 | 1 | 0.44 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 24.835 | 0.83 | 1.801 / 34.97 | element 1 |
| 2 | 16.341 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 76.979 | 0.15 | air |  |
| 4 | 21.495 | 2.23 | 1.497 / 81.54 | element 3 |
| 5 | 144.658 | d5 | air |  |
| 6 | 679.58 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 5.895 | 2.39 | air |  |
| 8 | -26.792 | 0.4 | 1.72916 / 54.68 | element 5 |
| 9 | 17.687 | 0.2 | air |  |
| 10 | 11.217 | 1.13 | 1.94595 / 17.98 | element 6 |
| 11 | 39.935 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 6.045 | 2.87 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -17.33 | 0.73 | air | asphere |
| 15 | 20.695 | 0.4 | 1.90366 / 31.31 | element 8 |
| 16 | 4.515 | 2.76 | 1.51633 / 64.14 | element 9 |
| 17 | -7.253 | d17 | air |  |
| 18 | -4.714 | 0.4 | 1.51633 / 64.14 | element 10 |
| 19 | 9.195 | d19 | air |  |
| 20 | 51.514 | 2.17 | 1.53071 / 55.6 | element 11 |
| 21 | -6.371 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -1.01518E-03 | -2.23928E-05 | -4.02266E-06 |
| 14 | 0 | 1.85402E-05 | -3.64816E-05 | -2.82883E-06 |
| 21 | 0 | 1.20763E-03 | -1.62921E-05 | 4.7627E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.52 | mm | 0.0181 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 13.27 | mm | 0.0531 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 69.3 | mm | 0.277 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
