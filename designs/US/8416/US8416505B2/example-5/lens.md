# Zoom lens, 11 elements, 4.39 to 91.52 mm, f/2.95 to 6.83

- lens: US8416505B2/example-5
- source: US8416505B2
- example: Example 5, TABLE-US-00005 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.39 to 91.52
- f_number: 2.95 to 6.83
- half_field_deg: 43.52 to 2.43
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 3 aspheric surfaces. The focal length is 4.39 to 91.52 mm at f/2.95 to
6.83, with a half field of 43.52 to 2.43 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d11 | d17 | d19 | d21 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.39 | 2.95 | 43.515 | 0.46 | 14.4 | 3.57 | 0.49 | 1.42 |
| 2 | 12.18 | 4.53 | 17.11 | 7.66 | 8.24 | 3.88 | 6.15 | 1.58 |
| 3 | 91.52 | 6.83 | 2.43 | 22.02 | 0.54 | 3.99 | 13.53 | 0.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 28.671 | 0.83 | 1.801 / 34.97 | element 1 |
| 2 | 17.55 | 3 | 1.497 / 81.54 | element 2 |
| 3 | 160.357 | 0.15 | air |  |
| 4 | 19.52 | 2.23 | 1.497 / 81.54 | element 3 |
| 5 | 118.212 | d5 | air |  |
| 6 | -177.924 | 0.4 | 1.883 / 40.76 | element 4 |
| 7 | 5.95 | 2.46 | air |  |
| 8 | -16.543 | 0.4 | 1.72916 / 54.68 | element 5 |
| 9 | 15.575 | 0.2 | air |  |
| 10 | 11.548 | 1.13 | 1.94595 / 17.98 | element 6 |
| 11 | 79.158 | d11 | air |  |
| 12 | infinity | 0.66 | air | stop |
| 13 | 5.486 | 2.84 | 1.58313 / 59.38 | element 7, asphere |
| 14 | -39.378 | 0.63 | air | asphere |
| 15 | 15.425 | 0.4 | 1.90366 / 31.31 | element 8 |
| 16 | 4.19 | 3.13 | 1.51633 / 64.14 | element 9 |
| 17 | -8.177 | d17 | air |  |
| 18 | -4.463 | 0.4 | 1.51633 / 64.14 | element 10 |
| 19 | 18.084 | d19 | air |  |
| 20 | 38.07 | 3.07 | 1.53071 / 55.6 | element 11 |
| 21 | -6.331 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | 0.51 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 13 | 0 | -8.34408E-04 | -2.05634E-05 | -2.11872E-06 |
| 14 | 0 | 1.00116E-04 | -2.12976E-05 | -2.06386E-06 |
| 21 | 0 | 1.40798E-03 | -2.0658E-05 | 5.5819E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.39 | mm | 0.0176 | printed | TABLE-US-00005 or the text next to it |
| f_2 | focal length | position 2 | 12.18 | mm | 0.0487 | printed | TABLE-US-00005 or the text next to it |
| f_3 | focal length | position 3 | 91.52 | mm | 0.366 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
