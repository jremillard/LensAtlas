# Zoom lens, 17 elements, 27.85 to 37.5 mm, f/3.06 to 3.1

- lens: US9052495B2/example-3
- source: US9052495B2
- example: Numerical Example 3, TABLE-US-00003 in text.md
- type: zoom lens
- elements: 17
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 27.85 to 37.5
- f_number: 3.06 to 3.1
- half_field_deg: 35.98 to 28.34
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and optical apparatus including the
same". It has 17 elements and 4 aspheric surfaces. The focal length is 27.85 to 37.5 mm at f/3.06 to
3.1, with a half field of 35.98 to 28.34 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 20.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane at the printed distance, the last thickness.

| position | focal length | F-number | half field (deg) | d10 | d12 | d19 | d29 |
|---|---|---|---|---|---|---|---|
| 1 | 27.85 | 3.06 | 35.98 | 7.75 | 30.9 | 1 | 1 |
| 2 | 32.85 | 3.08 | 31.62 | 3.21 | 16.79 | 17.13 | 3.53 |
| 3 | 37.5 | 3.1 | 28.34 | 3.33 | 1 | 30.94 | 5.39 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 54.544 | 2 | 1.51742 / 52.4 | element 1 |
| 2 | 34.054 | 5.36 | air |  |
| 3 | 59.011 | 2 | 1.51633 / 64.1 | element 2, asphere |
| 4 | 30.637 | 15.77 | air |  |
| 5 | -92.638 | 2 | 1.6404 / 18.9 | element 3, asphere |
| 6 | 64.362 | 17.8 | air | asphere |
| 7 | 97.336 | 9.72 | 1.6355 / 23.9 | element 4 |
| 8 | -91.502 | 0.15 | air |  |
| 9 | 256.347 | 2 | 1.69895 / 30.1 | element 5 |
| 10 | 68.749 | d10 | air |  |
| 11 | 85.766 | 4.19 | 1.84666 / 23.9 | element 6 |
| 12 | 170.41 | d12 | air |  |
| 13 | 116.171 | 4.24 | 1.84666 / 23.9 | element 7 |
| 14 | 1184.915 | 20.84 | air |  |
| 15 | -48.877 | 2 | 1.738 / 32.3 | element 8 |
| 16 | 60.833 | 6.84 | 1.48749 / 70.2 | element 9 |
| 17 | -94.919 | 0.15 | air |  |
| 18 | 235.878 | 5.97 | 1.6779 / 54.9 | element 10 |
| 19 | -53.191 | d19 | air | asphere |
| 20 | infinity | 13.72 | air | stop |
| 21 | 51.507 | 6.63 | 1.7552 / 27.5 | element 11 |
| 22 | -31.436 | 2.84 | 1.834 / 37.2 | element 12 |
| 23 | 34.136 | 22.3 | air |  |
| 24 | -151.679 | 10.6 | 1.497 / 81.5 | element 13 |
| 25 | -29.13 | 0.15 | air |  |
| 26 | -34.042 | 2 | 1.8044 / 39.6 | element 14 |
| 27 | -52.678 | 1.98 | air |  |
| 28 | 64.582 | 10.7 | 1.497 / 81.5 | element 15 |
| 29 | -171.703 | d29 | air |  |
| 30 | 174.618 | 2 | 1.85026 / 32.3 | element 16 |
| 31 | 39.979 | 13.42 | 1.56907 / 71.3 | element 17 |
| 32 | -167.332 | 5.05 | air |  |
| 33 | infinity | 50 | 1.51633 / 64.1 |  |
| 34 | infinity | 0 | air |  |
| 35 | infinity | 36 | 1.6968 / 55.5 |  |
| 36 | infinity | 2.92 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0.540289 | 2.07793E-06 | 1.42372E-09 | -1.07505E-12 | 1.42901E-15 |
| 5 | 0 | 1.42402E-08 | 0 | 3.44398E-14 | -6.78266E-18 |
| 6 | 0 | -4.36955E-08 | 0 | -8.29705E-14 | -1.35653E-16 |
| 19 | -0.0121961 | -1.08345E-07 | 3.50399E-10 | -1.52346E-12 | 1.80738E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 27.85 | mm | 0.111 | printed | TABLE-US-00003 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 2.92 | mm | 0.0139 | printed | TABLE-US-00003 or the text next to it |
| f_2 | focal length | position 2 | 32.85 | mm | 0.131 | printed | TABLE-US-00003 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 2.92 | mm | 0.0164 | printed | TABLE-US-00003 or the text next to it |
| f_3 | focal length | position 3 | 37.5 | mm | 0.15 | printed | TABLE-US-00003 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 2.92 | mm | 0.0187 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
