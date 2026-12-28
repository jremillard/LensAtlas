# Zoom lens, 18 elements, 16.53 to 237.95 mm, f/3.42 to 5.88

- lens: US9134512B2/embodiment-6
- source: US9134512B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: zoom lens
- elements: 18
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 16.53 to 237.95
- f_number: 3.42 to 5.88
- half_field_deg: 39.56 to 3.29
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Canon Kabushiki Kaisha from the patent "Zoom lens and image pickup apparatus having
the same". It has 18 elements and 4 aspheric surfaces. The focal length is 16.53 to 237.95 mm at
f/3.42 to 5.88, with a half field of 39.56 to 3.29 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 14.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d5 | d13 | d19 | d22 | d29 | d32 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | 16.53 | 3.42 | 39.56 | 0.96 | 30.58 | 1.95 | 9.85 | 0.5 | 35.81 |
| 2 | 54.38 | 4.72 | 14.1 | 31.96 | 12.66 | 6.83 | 4.97 | 1.99 | 52.23 |
| 3 | 237.95 | 5.88 | 3.29 | 62.96 | 0.99 | 10.61 | 1.19 | 0.97 | 64.92 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 112.705 | 1.25 | 1.738 / 32.3 | element 1 |
| 2 | 55.432 | 7.64 | 1.497 / 81.5 | element 2 |
| 3 | -2753.053 | 0.12 | air |  |
| 4 | 56.614 | 5.02 | 1.603 / 65.4 | element 3 |
| 5 | 210.789 | d5 | air |  |
| 6 | 54.671 | 1.2 | 1.883 / 40.8 | element 4, asphere |
| 7 | 13.657 | 6.67 | air |  |
| 8 | -33.734 | 1.19 | 1.883 / 40.8 | element 5 |
| 9 | 35.557 | 0.15 | air |  |
| 10 | 28.953 | 4.58 | 1.84666 / 23.9 | element 6 |
| 11 | -30.521 | 0.93 | air |  |
| 12 | -20.391 | 1.2 | 1.7725 / 49.6 | element 7 |
| 13 | -68.003 | d13 | air |  |
| 14 | infinity | 1 | air | stop |
| 15 | 22.967 | 3.31 | 1.68893 / 31.1 | element 8 |
| 16 | -947.226 | 0.15 | air | asphere |
| 17 | 37.902 | 1.07 | 1.80518 / 25.4 | element 9 |
| 18 | 13.701 | 5.39 | 1.51633 / 64.1 | element 10 |
| 19 | -61.032 | d19 | air |  |
| 20 | -29.117 | 2.66 | 1.85026 / 32.3 | element 11, asphere |
| 21 | -14.23 | 1 | 1.72916 / 54.7 | element 12 |
| 22 | 107.497 | d22 | air |  |
| 23 | 120.621 | 3.76 | 1.48749 / 70.2 | element 13, asphere |
| 24 | -20.796 | 0 | air |  |
| 25 | 71.956 | 4.17 | 1.497 / 81.5 | element 14 |
| 26 | -20.21 | 1.2 | 1.84666 / 23.9 | element 15 |
| 27 | 147.624 | 0.32 | air |  |
| 28 | 49.357 | 4.06 | 1.71736 / 29.5 | element 16 |
| 29 | -41.276 | d29 | air |  |
| 30 | -247.069 | 2.22 | 1.92286 / 18.9 | element 17 |
| 31 | -48.567 | 1.19 | 1.883 / 40.8 | element 18 |
| 32 | 45.614 | d32 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 6 | 0 | 6.30178E-06 | 1.50511E-08 | -2.05234E-10 | 6.44127E-13 |
| 16 | 0 | 1.05568E-05 | 1.21789E-08 | -5.6336E-11 | 0 |
| 20 | 0 | 5.19379E-06 | 5.86158E-09 | -4.04284E-10 | 2.91147E-12 |
| 23 | 0 | -2.55268E-05 | 1.94963E-08 | -1.64421E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 16.53 | mm | 0.0661 | printed | TABLE-US-00006 or the text next to it |
| f_2 | focal length | position 2 | 54.38 | mm | 0.218 | printed | TABLE-US-00006 or the text next to it |
| f_3 | focal length | position 3 | 237.95 | mm | 0.952 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
