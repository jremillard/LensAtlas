# Zoom lens, 11 elements, 4.56 to 103.04 mm, f/2.84 to 7.02

- lens: US8564711B2/example-7
- source: US8564711B2
- example: Example 7, TABLE-US-00007 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 5
- object: infinity
- focal_length_mm: 4.56 to 103.04
- f_number: 2.84 to 7.02
- half_field_deg: 44.24 to 2.06
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus having
the same". It has 11 elements and 6 aspheric surfaces. The focal length is 4.56 to 103.04 mm at
f/2.84 to 7.02, with a half field of 44.24 to 2.06 degrees. The table gives 5 positions.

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
| 1 | 4.56 | 2.84 | 44.24 | 0.3 | 20.43 | 3.87 | 2.6 | 4.35 |
| 2 | 9.44 | 3.78 | 21.555 | 6.33 | 13.26 | 5.15 | 6.99 | 3.54 |
| 3 | 20.67 | 4.9 | 10.09 | 14.07 | 8.27 | 7.29 | 10.22 | 2.58 |
| 4 | 45.95 | 5.97 | 4.595 | 21.23 | 4.18 | 10.52 | 11.11 | 2 |
| 5 | 103.04 | 7.02 | 2.065 | 27.14 | 1.2 | 11.05 | 14.73 | 2.07 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 52.186 | 1 | 1.90366 / 31.32 | element 1 |
| 2 | 28.821 | 0.1 | air |  |
| 3 | 28.348 | 3.1 | 1.497 / 81.54 | element 2 |
| 4 | -153.555 | 0.1 | air |  |
| 5 | 23.685 | 1.92 | 1.59282 / 68.63 | element 3 |
| 6 | 65.789 | d6 | air |  |
| 7 | 38.971 | 0.4 | 1.883 / 40.76 | element 4 |
| 8 | 6.502 | 3.43 | air |  |
| 9 | -10.164 | 0.4 | 1.7432 / 49.34 | element 5, asphere |
| 10 | 22.372 | 0.3 | air | asphere |
| 11 | 15.124 | 1.53 | 1.94595 / 17.98 | element 6 |
| 12 | infinity | d12 | air |  |
| 13 | infinity | 0 | air | stop |
| 14 | 6.2 | 1.92 | 1.58313 / 59.38 | element 7, asphere |
| 15 | -742.942 | 0.8 | air | asphere |
| 16 | 16.607 | 0.4 | 1.91082 / 35.25 | element 8 |
| 17 | 4.618 | 2.89 | 1.51633 / 64.14 | element 9 |
| 18 | -11.107 | d18 | air |  |
| 19 | -54.409 | 0.6 | 1.55025 / 62.06 | element 10 |
| 20 | 7.651 | d20 | air |  |
| 21 | 97.373 | 2.4 | 1.497 / 81.54 | element 11, asphere |
| 22 | -9.604 | d22 | air | asphere |
| 23 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 24 | infinity | 0.5 | air |  |
| 25 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 26 | infinity | 0.37 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 3.69E-05 | -1.86E-07 | -4.84E-08 |
| 10 | 0 | 1.1E-04 | 1.79E-06 | 0 |
| 14 | 0 | -1.79E-04 | 8.63E-07 | -2.36E-08 |
| 15 | 0 | 4.65E-04 | 1.1E-06 | 0 |
| 21 | 0 | -2.92E-04 | -3.63E-06 | 0 |
| 22 | 0 | 1.59E-04 | -7.65E-06 | 6.92E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.56 | mm | 0.0182 | printed | TABLE-US-00007 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 44.24 deg, position 1 | 3.86 | mm | 0.0772 | printed | TABLE-US-00007 or the text next to it |
| f_2 | focal length | position 2 | 9.44 | mm | 0.0378 | printed | TABLE-US-00007 or the text next to it |
| f_3 | focal length | position 3 | 20.67 | mm | 0.0827 | printed | TABLE-US-00007 or the text next to it |
| f_4 | focal length | position 4 | 45.95 | mm | 0.184 | printed | TABLE-US-00007 or the text next to it |
| f_5 | focal length | position 5 | 103.04 | mm | 0.412 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
