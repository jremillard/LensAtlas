# Zoom lens, 11 elements, 4.41 to 88.38 mm, f/2.93 to 6.71

- lens: US8416505B2/example-4
- source: US8416505B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.41 to 88.38
- f_number: 2.93 to 6.71
- half_field_deg: 43.63 to 2.52
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.41 to 88.38 mm at f/2.93 to
6.71, with a half field of 43.63 to 2.52 degrees. The table gives 3 positions.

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
| 1 | 4.41 | 2.93 | 43.63 | 0.46 | 14.39 | 3.9 | 0.41 | 1 | 0.51 |
| 2 | 12.24 | 4.55 | 17.045 | 7.61 | 8.3 | 3.99 | 6.19 | 1.33 | 0.55 |
| 3 | 88.38 | 6.71 | 2.515 | 22.03 | 0.54 | 3.97 | 13.44 | 0.75 | 0.53 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 29.605 | 0.83 | 1.801 / 34.97 | element 1 |
| 2 | 17.88 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 188.328 | 0.15 | air |  |
| 4 | 19.808 | 2.23 | 1.497 / 81.54 | element 3 |
| 5 | 132.819 | d5 | air |  |
| 6 | -117.028 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 5.98 | 2.47 | air |  |
| 8 | -16.68 | 0.4 | 1.72916 / 54.68 | element 5 |
| 9 | 17.12 | 0.2 | air |  |
| 10 | 11.441 | 1.13 | 1.94595 / 17.98 | element 6 |
| 11 | 72.766 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 5.494 | 2.84 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -40.404 | 0.63 | air | asphere |
| 15 | 15.696 | 0.4 | 1.90366 / 31.31 | element 8 |
| 16 | 4.16 | 3.14 | 1.51633 / 64.14 | element 9 |
| 17 | -8.145 | d17 | air |  |
| 18 | -4.424 | 0.4 | 1.51633 / 64.14 | element 10 |
| 19 | 19.387 | d19 | air |  |
| 20 | 33.604 | 3.04 | 1.53071 / 55.6 | element 11 |
| 21 | -6.305 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -8.60497E-04 | -1.99413E-05 | -2.00308E-06 |
| 14 | 0 | 4.63011E-05 | -1.65346E-05 | -2.22887E-06 |
| 21 | 0 | 1.86983E-03 | -5.15517E-05 | 1.14256E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.41 | mm | 0.0176 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 12.24 | mm | 0.049 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 88.38 | mm | 0.354 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
