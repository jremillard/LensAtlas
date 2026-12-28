# Zoom lens, 11 elements, 4.55 to 139.9 mm, f/3.21 to 6.5

- lens: US8416505B2/example-10
- source: US8416505B2
- example: Example 10, TABLE-US-00010 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 139.9
- f_number: 3.21 to 6.5
- half_field_deg: 41.07 to 1.6
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.55 to 139.9 mm at f/3.21 to
6.5, with a half field of 41.07 to 1.6 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 13.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d6 | d12 | d18 | d20 | d22 |
|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.21 | 41.07 | 0.4 | 19.23 | 2.63 | 1.56 | 5.49 |
| 2 | 23 | 4.79 | 8.91 | 18.74 | 5.62 | 8.97 | 3.55 | 3.71 |
| 3 | 139.9 | 6.5 | 1.605 | 33.29 | 0.9 | 5.46 | 16.17 | 0.8 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 63.024 | 1.2 | 1.883 / 40.76 | element 1 |
| 2 | 27.945 | 0.99 | air |  |
| 3 | 36.559 | 3.67 | 1.437 / 95.1 | element 2 |
| 4 | -108.511 | 0.15 | air |  |
| 5 | 22.72 | 3.96 | 1.497 / 81.54 | element 3 |
| 6 | -729.394 | d6 | air |  |
| 7 | 250 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 8.45 | 3.08 | air |  |
| 9 | -10.436 | 0.45 | 1.854 / 40.39 | element 5, asphere |
| 10 | 14.266 | 0.25 | air | asphere |
| 11 | 17.445 | 1.91 | 1.94595 / 17.98 | element 6 |
| 12 | -30.562 | d12 | air |  |
| 13 | infinity | 0.3 | air | stop |
| 14 | 6.745 | 2.15 | 1.55332 / 71.68 | element 7, asphere |
| 15 | -28.931 | 1.59 | air | asphere |
| 16 | 14.189 | 0.7 | 1.90366 / 31.32 | element 8 |
| 17 | 4.643 | 2.46 | 1.51823 / 58.9 | element 9 |
| 18 | -19.128 | d18 | air |  |
| 19 | -35.904 | 0.4 | 1.59201 / 67.02 | element 10 |
| 20 | 7.307 | d20 | air |  |
| 21 | 34.21 | 2.57 | 1.58913 / 61.15 | element 11, asphere |
| 22 | -10.764 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.4 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.53 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | -2.17523E-05 | 5.0046E-06 | 4.07235E-08 |
| 10 | 0 | -1.40927E-04 | 6.31214E-06 | 0 |
| 14 | 0 | -2.52496E-04 | 7.20719E-07 | 0 |
| 15 | 0 | 3.2535E-04 | 2.95802E-06 | 0 |
| 21 | 0 | 4.25796E-05 | 2.19625E-05 | 0 |
| 22 | 0 | 2.76946E-04 | 2.02688E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00010 or the text next to it |
| f_2 | focal length | position 2 | 23 | mm | 0.092 | printed | TABLE-US-00010 or the text next to it |
| f_3 | focal length | position 3 | 139.9 | mm | 0.56 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
