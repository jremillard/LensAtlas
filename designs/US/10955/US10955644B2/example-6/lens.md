# Zoom lens, 22 elements, 140.63 to 360.31 mm, f/4.21

- lens: US10955644B2/example-6
- source: US10955644B2
- example: Example 6, TABLE-US-00008 in text.md
- type: zoom lens
- elements: 22
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 140.63 to 360.31
- f_number: 4.21
- half_field_deg: 4.34 to 1.71
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by OLYMPUS CORPORATION from the patent "Zoom optical system, image pickup optical
system, and image pickup apparatus using the same". It has 22 elements and 2 aspheric surfaces. The
focal length is 140.63 to 360.31 mm at f/4.21, with a half field of 4.34 to 1.71 degrees. The table
gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d10 | d26 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|
| 1 | 140.63 | 4.21 | 4.345 | 4.27 | 66.32 | 13.96 | 14.81 | 7.29 |
| 2 | 220.6 | 4.21 | 2.775 | 37.72 | 32.87 | 12.73 | 14.99 | 8.34 |
| 3 | 360.31 | 4.21 | 1.71 | 69.09 | 1.5 | 3 | 23 | 10.06 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 133.168 | 11.81 | 1.48749 / 70.23 | element 1 |
| 2 | -2359.129 | 0.2 | air |  |
| 3 | 116.357 | 3.8 | 1.834 / 37.16 | element 2 |
| 4 | 70.858 | 15.07 | 1.43875 / 94.66 | element 3 |
| 5 | 899.129 | d5 | air |  |
| 6 | -1781.962 | 2.35 | 1.48749 / 70.23 | element 4 |
| 7 | 46.329 | 5.97 | 1.85478 / 24.8 | element 5 |
| 8 | 66.914 | 5.15 | air |  |
| 9 | -187.736 | 1.8 | 1.6968 / 55.53 | element 6 |
| 10 | 151.953 | d10 | air |  |
| 11 | 54.375 | 7.87 | 1.70154 / 41.24 | element 7 |
| 12 | -528.893 | 0.55 | air |  |
| 13 | 36.389 | 8.56 | 1.497 / 81.54 | element 8 |
| 14 | -187.152 | 1.8 | 1.883 / 40.76 | element 9 |
| 15 | 152.853 | 4.91 | air |  |
| 16 | infinity | 2.6 | air | stop |
| 17 | 96.92 | 1.51 | 2.001 / 29.13 | element 10 |
| 18 | 23.355 | 7.03 | 1.497 / 81.54 | element 11 |
| 19 | 165.16 | 7.35 | air |  |
| 20 | -279.36 | 3.4 | 1.801 / 34.97 | element 12 |
| 21 | -35.122 | 1 | 1.6968 / 55.53 | element 13 |
| 22 | 87.557 | 1.41 | air |  |
| 23 | -386.52 | 1 | 1.788 / 47.37 | element 14 |
| 24 | 70.056 | 3.5 | air |  |
| 25 | 25.776 | 6.84 | 1.61881 / 63.85 | element 15, asphere |
| 26 | -57.485 | d26 | air | asphere |
| 27 | 68.637 | 1 | 1.83481 / 42.73 | element 16 |
| 28 | 16.711 | 2.1 | 1.8081 / 22.76 | element 17 |
| 29 | 22.025 | d29 | air |  |
| 30 | -135.932 | 2.4 | 1.76182 / 26.52 | element 18 |
| 31 | -16.289 | 1 | 1.883 / 40.76 | element 19 |
| 32 | 39.756 | d32 | air |  |
| 33 | 53.677 | 5 | 1.84666 / 23.78 | element 20 |
| 34 | -31.22 | 0.2 | air |  |
| 35 | -65.245 | 4.5 | 1.8 / 29.84 | element 21 |
| 36 | -17.459 | 1.5 | 1.94595 / 17.98 | element 22 |
| 37 | -109.637 | 25.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 25 | 0 | -1.09321E-05 | -6.77521E-09 | -9.79193E-12 |
| 26 | 0 | 3.46924E-06 | -6.11169E-09 | 2.50249E-12 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 140.63 | mm | 0.563 | printed | TABLE-US-00008 or the text next to it |
| f_2 | focal length | position 2 | 220.6 | mm | 0.882 | printed | TABLE-US-00008 or the text next to it |
| f_3 | focal length | position 3 | 360.31 | mm | 1.44 | printed | TABLE-US-00008 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
