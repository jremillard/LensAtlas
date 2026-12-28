# Zoom lens, 9 elements, 3.41 to 9.71 mm, f/2.42 to 4.6

- lens: US9291799B2/example-4
- source: US9291799B2
- example: Example 4, TABLE-US-00004 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 3.41 to 9.71
- f_number: 2.42 to 4.6
- half_field_deg: 34.94 to 12.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom lens, image pickup apparatus using the
same, and information processing apparatus". It has 9 elements and 9 aspheric surfaces. The focal
length is 3.41 to 9.71 mm at f/2.42 to 4.6, with a half field of 34.94 to 12.71 degrees. The table
gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d14 | d18 |
|---|---|---|---|---|---|---|
| 1 | 3.41 | 2.42 | 34.94 | 7.21 | 1.86 | 1.27 |
| 2 | 5.73 | 3.41 | 21.25 | 4.09 | 0.92 | 5.33 |
| 3 | 9.71 | 4.6 | 12.71 | 0.75 | 2.5 | 7.09 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 200 | 0.4 | 1.72903 / 54.04 | element 1 |
| 2 | 3.375 | 1.22 | air | asphere |
| 3 | infinity | 4.7 | 1.883 / 40.8 |  |
| 4 | infinity | 0.18 | air |  |
| 5 | 8.4 | 0.8 | 1.94595 / 17.98 | element 2 |
| 6 | 11.572 | d6 | air |  |
| 7 | infinity | -0.5 | air | stop |
| 8 | 4.397 | 1.39 | 1.62263 / 58.16 | element 3, asphere |
| 9 | -31.947 | 0.5 | air | asphere |
| 10 | 4.473 | 1.01 | 1.497 / 81.54 | element 4 |
| 11 | 29.847 | 0.4 | 2.001 / 29.13 | element 5 |
| 12 | 3.31 | 0.29 | air |  |
| 13 | 5.543 | 1.17 | 1.53367 / 55.82 | element 6, asphere |
| 14 | -8.711 | d14 | air | asphere |
| 15 | 58.308 | 1.16 | 1.53367 / 55.82 | element 7 |
| 16 | 4.332 | 0.16 | air | asphere |
| 17 | 4.986 | 0.54 | 1.63493 / 23.9 | element 8, asphere |
| 18 | 6.609 | d18 | air |  |
| 19 | 8.95 | 0.9 | 1.53367 / 55.82 | element 9, asphere |
| 20 | -14.641 | 0.3 | air | asphere |
| 21 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 22 | infinity | 0.7 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | -0.432 | -1.16535E-03 | 3.93914E-05 | -5.88806E-06 | 0 |
| 8 | -1.875 | 1.60384E-03 | -6.53111E-06 | -1.65869E-05 | 1.25589E-06 |
| 9 | 4.366 | 1.95308E-04 | -3.13082E-05 | -1.26102E-05 | 1.20565E-06 |
| 13 | 0 | -5.37169E-04 | 2.51737E-05 | 0 | 0 |
| 14 | -5 | -4.01184E-05 | 1.19704E-04 | 0 | 0 |
| 16 | 0 | 8.99287E-03 | -1.2803E-03 | 0 | 0 |
| 17 | 0 | 6.93301E-03 | -9.33535E-04 | 0 | 0 |
| 19 | 0 | -2.91744E-03 | 1E-04 | 0 | 0 |
| 20 | 0 | 9.08723E-05 | -1.68958E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 3.41 | mm | 0.0136 | printed | TABLE-US-00004 or the text next to it |
| f_2 | focal length | position 2 | 5.73 | mm | 0.0229 | printed | TABLE-US-00004 or the text next to it |
| f_3 | focal length | position 3 | 9.71 | mm | 0.0388 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
