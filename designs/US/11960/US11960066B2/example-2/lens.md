# Zoom lens, 13 elements, 9.27 to 66 mm, f/2.92

- lens: US11960066B2/example-2
- source: US11960066B2
- example: Numerical Example 2, TABLE-US-00002 in text.md
- type: zoom lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 9.27 to 66
- f_number: 2.92
- half_field_deg: 41.18 to 6.13
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by CANON KABUSHIKI KAISHA from the patent "Zoom lens and image pickup apparatus". It has
13 elements and 8 aspheric surfaces. The focal length is 9.27 to 66 mm at f/2.92, with a half field
of 41.18 to 6.13 degrees. The table gives 3 positions.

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

| position | focal length | F-number | half field (deg) | d5 | d12 | d20 | d22 | d24 |
|---|---|---|---|---|---|---|---|---|
| 1 | 9.27 | 2.92 | 41.18 | 1 | 21.37 | 2.74 | 3.59 | 11.1 |
| 2 | 25.02 | 2.92 | 15.73 | 15.88 | 6.03 | 7.09 | 12.45 | 9.23 |
| 3 | 66 | 2.92 | 6.13 | 40.84 | 3.87 | 5.35 | 21.01 | 8.22 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 83.118 | 1.4 | 1.84666 / 23.8 | element 1 |
| 2 | 56.427 | 6.85 | 1.497 / 81.5 | element 2 |
| 3 | -1326.263 | 0.2 | air |  |
| 4 | 48.649 | 5.26 | 1.59349 / 67 | element 3 |
| 5 | 148.191 | d5 | air |  |
| 6 | 183.953 | 0.8 | 1.755 / 52.3 | element 4 |
| 7 | 11.681 | 5.86 | air |  |
| 8 | -51.451 | 0.8 | 1.437 / 95.1 | element 5 |
| 9 | 13.472 | 3.67 | 2.00069 / 25.5 | element 6 |
| 10 | 34.94 | 1.76 | air |  |
| 11 | -35.851 | 0.9 | 1.6935 / 53.2 | element 7 |
| 12 | 892.261 | d12 | air |  |
| 13 | infinity | 1 | air | stop |
| 14 | 18.698 | 3.68 | 1.59201 / 67 | element 8, asphere |
| 15 | -155.4 | 2.76 | air | asphere |
| 16 | 26.703 | 5.55 | 1.59349 / 67 | element 9 |
| 17 | -12.422 | 1 | 1.74951 / 35.3 | element 10 |
| 18 | 18.379 | 1.68 | air |  |
| 19 | 14.044 | 5.71 | 1.61997 / 63.9 | element 11, asphere |
| 20 | -17.299 | d20 | air | asphere |
| 21 | -87.154 | 0.95 | 1.6968 / 55.5 | element 12, asphere |
| 22 | 13.514 | d22 | air | asphere |
| 23 | 66.645 | 3.62 | 1.8515 / 40.8 | element 13, asphere |
| 24 | -24.723 | d24 | air | asphere, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 14 | 0 | -3.19336E-05 | 2.75554E-08 | 8.65981E-10 | -4.45959E-11 | 0 |
| 15 | 0 | -3.32402E-05 | 2.70013E-07 | -9.74804E-10 | -4.38601E-11 | 0 |
| 19 | 0 | -1.24687E-04 | -1.46779E-08 | -2.71966E-09 | 7.08977E-11 | -2.2143E-12 |
| 20 | 0 | 3.46001E-05 | -4.17983E-07 | 6.61896E-09 | -8.28361E-11 | -9.12824E-13 |
| 21 | 0 | -1.41421E-05 | 1.31038E-07 | 3.35676E-08 | -5.80528E-10 | -4.18368E-12 |
| 22 | 0 | -4.16982E-05 | 9.65766E-07 | 1.61197E-09 | -2.42704E-10 | 0 |
| 23 | 0 | -5.15783E-05 | -8.15623E-08 | 3.11409E-09 | -2.21549E-11 | 0 |
| 24 | 0 | -2.28395E-05 | -8.86433E-08 | 3.4475E-09 | -2.40365E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 9.27 | mm | 0.0371 | printed | TABLE-US-00002 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 11.1 | mm | 0.051 | printed | TABLE-US-00002 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.18 deg, position 1 | 7.5 | mm | 0.15 | printed | TABLE-US-00002 or the text next to it |
| f_2 | focal length | position 2 | 25.02 | mm | 0.1 | printed | TABLE-US-00002 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 9.23 | mm | 0.0369 | printed | TABLE-US-00002 or the text next to it |
| f_3 | focal length | position 3 | 66 | mm | 0.264 | printed | TABLE-US-00002 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 8.22 | mm | 0.033 | printed | TABLE-US-00002 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
