# Zoom lens, 9 elements, 5.06 to 15.18 mm, f/3.42 to 6.1

- lens: US8279531B2/table-57
- source: US8279531B2
- example: Table 57, TABLE-US-00057 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.06 to 15.18
- f_number: 3.42 to 6.1
- half_field_deg: 41.07 to 14.01
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Panasonic Corporation from the patent "Zoom lens system, imaging device and camera".
It has 9 elements and 7 aspheric surfaces. The focal length is 5.06 to 15.18 mm at f/3.42 to 6.1,
with a half field of 41.07 to 14.01 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 8.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d7 | d15 | d17 | d21 |
|---|---|---|---|---|---|---|---|
| 1 | 5.06 | 3.42036 | 41.0695 | 11.1644 | 3.6 | 2.6 | 0.369762 |
| 2 | 8.76 | 4.64963 | 24.2213 | 5.8484 | 4.909 | 6.607 | 0.349667 |
| 3 | 15.18 | 6.09956 | 14.0117 | 0.9 | 9.7442 | 6.7202 | 0.382038 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 32.169 | 0.5 | 1.85976 / 40.6 | element 1, asphere |
| 2 | 8.0546 | 2.4 | air | asphere |
| 3 | infinity | 8.2 | 1.90366 / 31.3 |  |
| 4 | infinity | 1.7948 | air |  |
| 5 | -7.293 | 0.4 | 1.72916 / 54.7 | element 2 |
| 6 | 51.6702 | 1.2561 | 1.84666 / 23.8 | element 3 |
| 7 | -16.0168 | d7 | air |  |
| 8 | infinity | -0.2 | air | stop |
| 9 | 6.3161 | 1.7924 | 1.51443 / 63.3 | element 4, asphere |
| 10 | -31.9471 | 1.1553 | air |  |
| 11 | 14.4763 | 1.6869 | 1.497 / 81.6 | element 5 |
| 12 | -9.2339 | 0.4 | 1.8061 / 33.3 | element 6 |
| 13 | 12.3764 | 0.3422 | air |  |
| 14 | 12.6419 | 1.6891 | 1.51443 / 63.3 | element 7, asphere |
| 15 | -9.6528 | d15 | air |  |
| 16 | -18.0253 | 1 | 1.60602 / 57.4 | element 8, asphere |
| 17 | 9.4154 | d17 | air |  |
| 18 | 12.0459 | 2.3188 | 1.60602 / 57.4 | element 9, asphere |
| 19 | -37.5226 | 3 | air | asphere |
| 20 | infinity | 0.9 | 1.5168 / 64.2 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.01532E-04 | 6.38228E-06 | -7.4156E-08 | 0 |
| 2 | 0 | 1.33841E-05 | 6.04275E-06 | 3.07502E-07 | -4.24528E-09 |
| 9 | -0.855586 | 2.51345E-04 | -6.61856E-06 | 1.04518E-06 | -4.26656E-08 |
| 14 | 0 | -1.30679E-03 | -3.99207E-07 | -1.18313E-06 | 0 |
| 16 | 0 | -5.52385E-05 | 2.81045E-05 | -2.69002E-06 | 0 |
| 18 | 0 | 7.91723E-04 | -3.20236E-06 | 7.90273E-08 | 0 |
| 19 | 0 | 1.29141E-03 | -1.2834E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.06 | mm | 0.0202 | printed | TABLE-US-00057 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.36982 | mm | 0.006 | printed | TABLE-US-00057 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 41.0695 deg, position 1 | 3.83 | mm | 0.0766 | printed | TABLE-US-00057 or the text next to it |
| f_2 | focal length | position 2 | 8.76 | mm | 0.035 | printed | TABLE-US-00057 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.34977 | mm | 0.006 | printed | TABLE-US-00057 or the text next to it |
| f_3 | focal length | position 3 | 15.18 | mm | 0.0607 | printed | TABLE-US-00057 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.38215 | mm | 0.00759 | printed | TABLE-US-00057 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field.
