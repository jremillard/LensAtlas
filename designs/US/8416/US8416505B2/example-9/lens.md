# Zoom lens, 11 elements, 4.55 to 140.07 mm, f/3.18 to 7.06

- lens: US8416505B2/example-9
- source: US8416505B2
- example: Example 9, TABLE-US-00009 in text.md
- type: zoom lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 4.55 to 140.07
- f_number: 3.18 to 7.06
- half_field_deg: 41.69 to 1.51
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Olympus Imaging Corp. from the patent "Zoom lens and image pickup apparatus using the
same". It has 11 elements and 4 aspheric surfaces. The focal length is 4.55 to 140.07 mm at f/3.18
to 7.06, with a half field of 41.69 to 1.51 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d6 | d11 | d17 | d19 | d21 | d25 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 4.55 | 3.18 | 41.685 | 0.31 | 21.81 | 3.4 | 1.75 | 5.91 | 0.52 |
| 2 | 24.27 | 5.24 | 8.43 | 13.94 | 5.79 | 12.91 | 2.2 | 5.68 | 0.6 |
| 3 | 140.07 | 7.06 | 1.515 | 29.15 | 0.9 | 9.95 | 13.88 | 4.12 | 0.57 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 39.357 | 1.1 | 1.91082 / 35.25 | element 1 |
| 2 | 23.644 | 0.1 | air |  |
| 3 | 23.366 | 3.46 | 1.497 / 81.54 | element 2 |
| 4 | -828.057 | 0.15 | air |  |
| 5 | 25.151 | 2.38 | 1.497 / 81.54 | element 3 |
| 6 | 161.378 | d6 | air |  |
| 7 | 66.195 | 0.4 | 1.788 / 47.37 | element 4 |
| 8 | 7.045 | 3.13 | air |  |
| 9 | -9.925 | 0.64 | 1.80139 / 45.45 | element 5, asphere |
| 10 | 11.035 | 2.25 | 1.92286 / 20.88 | element 6 |
| 11 | -88.816 | d11 | air |  |
| 12 | infinity | 0.3 | air | stop |
| 13 | 6.012 | 2.18 | 1.4971 / 81.56 | element 7, asphere |
| 14 | -18.662 | 0.79 | air | asphere |
| 15 | 22.744 | 0.7 | 1.883 / 40.8 | element 8 |
| 16 | 4.406 | 2.71 | 1.58313 / 59.46 | element 9 |
| 17 | -28.325 | d17 | air |  |
| 18 | -39.619 | 0.4 | 1.59282 / 68.63 | element 10 |
| 19 | 8.516 | d19 | air |  |
| 20 | 205.026 | 2.84 | 1.51633 / 64.14 | element 11 |
| 21 | -8.832 | d21 | air | asphere |
| 22 | infinity | 0.3 | 1.51633 / 64.14 |  |
| 23 | infinity | 0.4 | air |  |
| 24 | infinity | 0.5 | 1.51633 / 64.14 |  |
| 25 | infinity | d25 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 9 | 0 | 1.05E-04 | -6.147E-06 | 6.975E-08 |
| 13 | 0 | -4.512E-04 | -9.05E-08 | -2.492E-07 |
| 14 | 0 | 3.188E-04 | 0 | 0 |
| 21 | 0 | 4.834E-04 | -4.615E-06 | 5.521E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 4.55 | mm | 0.0182 | printed | TABLE-US-00009 or the text next to it |
| f_2 | focal length | position 2 | 24.27 | mm | 0.0971 | printed | TABLE-US-00009 or the text next to it |
| f_3 | focal length | position 3 | 140.07 | mm | 0.56 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
