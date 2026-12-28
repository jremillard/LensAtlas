# Zoom lens, 22 elements, 152.71 to 391.26 mm, f/4.57

- lens: US10955644B2/example-12
- source: US10955644B2
- example: Example 12, TABLE-US-00014 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 152.71 to 391.26
- f_number: 4.57
- half_field_deg: 4.04 to 1.57
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 152.71 to 391.26 mm at f/4.57, with a half field of 4.04 to 1.57 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 24.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d26 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 152.71 | 4.57 | 4.04 | 22.15 | 70.41 | 4.1 | 21.3 | 3.65 |
| 2 | 239.55 | 4.57 | 2.57 | 58.58 | 33.98 | 6.69 | 18.69 | 3.67 |
| 3 | 391.26 | 4.57 | 1.575 | 91.06 | 1.5 | 3.81 | 21.6 | 3.64 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 186.56 | 7.92 | 1.48749 / 70.23 | element 1 |
| 2 | -2210.98 | 0.3 | air |  |
| 3 | 155.505 | 3 | 1.72047 / 34.71 | element 2 |
| 4 | 92.44 | 11.8 | 1.43875 / 94.66 | element 3 |
| 5 | 3662.903 | d5 | air |  |
| 6 | -1315.4 | 1.9 | 1.48749 / 70.23 | element 4 |
| 7 | 45.851 | 6.5 | 1.84666 / 23.78 | element 5 |
| 8 | 68.617 | 5.74 | air |  |
| 9 | -145.47 | 1.7 | 1.7725 / 49.6 | element 6 |
| 10 | 184.725 | d10 | air |  |
| 11 | 89.508 | 6.66 | 1.744 / 44.78 | element 7 |
| 12 | -230.408 | 19.2 | air |  |
| 13 | 50.748 | 6.83 | 1.497 / 81.54 | element 8 |
| 14 | -96.508 | 2 | 1.881 / 40.14 | element 9 |
| 15 | 71.593 | 0.25 | air |  |
| 16 | 35.629 | 10 | 1.8081 / 22.76 | element 10 |
| 17 | 23.15 | 6.5 | 1.43875 / 94.66 | element 11 |
| 18 | 168.72 | 3.5 | air |  |
| 19 | 77.949 | 3.8 | 1.83481 / 42.73 | element 12 |
| 20 | -74.361 | 0.9 | 1.53996 / 59.46 | element 13 |
| 21 | 33.975 | 11.37 | air |  |
| 22 | -45.008 | 0.9 | 1.70154 / 41.24 | element 14 |
| 23 | 446.846 | 3 | air |  |
| 24 | infinity | 1 | air | stop |
| 25 | 28.561 | 9.24 | 1.58313 / 59.38 | element 15, asphere |
| 26 | -46.437 | d26 | air | asphere |
| 27 | 152.108 | 1 | 1.883 / 40.76 | element 16 |
| 28 | 28.638 | 2 | 1.85478 / 24.8 | element 17 |
| 29 | 28.459 | d29 | air |  |
| 30 | -979.818 | 2.3 | 1.85478 / 24.8 | element 18 |
| 31 | -28.039 | 1 | 1.71999 / 50.23 | element 19 |
| 32 | 25.246 | d32 | air |  |
| 33 | 29.339 | 4 | 1.6134 / 44.27 | element 20 |
| 34 | 131.851 | 28.09 | air |  |
| 35 | -7634.218 | 4.2 | 1.738 / 32.26 | element 21 |
| 36 | -22.311 | 1.32 | 1.8081 / 22.76 | element 22 |
| 37 | -49 | 29.01 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 25 | 0 | -7.7579E-06 | 5.19318E-11 | -1.38826E-11 | 2.04906E-13 |
| 26 | 0 | 6.79048E-06 | -2.80188E-09 | -8.54943E-13 | 2.19885E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 152.71 | mm | 0.611 | printed | TABLE-US-00014 or the text next to it |
| f_2 | focal length | position 2 | 239.55 | mm | 0.958 | printed | TABLE-US-00014 or the text next to it |
| f_3 | focal length | position 3 | 391.26 | mm | 1.57 | printed | TABLE-US-00014 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
