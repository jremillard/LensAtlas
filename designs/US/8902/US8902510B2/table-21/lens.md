# Zoom lens, 9 elements, 5.14 to 14.89 mm, f/2.8 to 4.5

- lens: US8902510B2/table-21
- source: US8902510B2
- example: Table 21, TABLE-US-00021 in text.md
- type: zoom lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 3
- object: infinity
- focal_length_mm: 5.14 to 14.89
- f_number: 2.8 to 4.5
- half_field_deg: 46 to 17.5
- wavelength_um: 0.5876
- reading: program

## Description

A zoom lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Zoom lens system and optical
instrument using the same". It has 9 elements and 5 aspheric surfaces. The focal length is 5.14 to
14.89 mm at f/2.8 to 4.5, with a half field of 46 to 17.5 degrees. The table gives 3 positions.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 10.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: see the table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

| position | focal length | F-number | half field (deg) | d9 | d17 | d21 |
|---|---|---|---|---|---|---|
| 1 | 5.14 | 2.8 | 46 | 24.161 | 9.998 | 0.529257 |
| 2 | 10.01 | 3.6 | 25.4 | 8.022 | 15.997 | 0.527909 |
| 3 | 14.89 | 4.5 | 17.5 | 2.432 | 22.015 | 0.527525 |

The spaces d change between the positions. Their numbers are those of the surface before them.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 20.31 | 1.637 | 1.804 / 39.7 | element 1 |
| 2 | 15.604 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 12.698 | 1.505 | air | asphere |
| 4 | 18.24 | 1.2 | 1.83481 / 41.5 | element 3 |
| 5 | 8.984 | 4.375 | air |  |
| 6 | -70.473 | 1.518 | 1.7725 / 49.6 | element 4 |
| 7 | 13.085 | 3 | air |  |
| 8 | 19.22 | 2.562 | 1.84666 / 23.8 | element 5 |
| 9 | 163.157 | d9 | air |  |
| 10 | infinity | 1 | air | stop |
| 11 | 8.612 | 5.11 | 1.497 / 81.6 | element 6, asphere |
| 12 | -47.815 | 0.297 | air | asphere |
| 13 | 16.646 | 3.694 | 1.497 / 81.6 | element 7 |
| 14 | -14.006 | 2.02 | 1.834 / 37.3 | element 8 |
| 15 | 11.153 | 0.278 | air |  |
| 16 | 14.185 | 2.41 | 1.55332 / 71.7 | element 9, asphere |
| 17 | -19.638 | d17 | air | asphere |
| 18 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 19 | infinity | 0.62 | air |  |
| 20 | infinity | 0.5 | 1.51633 / 64.1 |  |
| 21 | infinity | d21 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | -6.151E-05 | -1.687E-07 | -2.832E-09 |
| 11 | 0 | -4.515E-05 | -6.491E-07 | 0 |
| 12 | 0 | 2.141E-04 | -3.737E-06 | 9.595E-08 |
| 16 | 0 | 3.267E-04 | -6.583E-06 | 0 |
| 17 | 0 | 4.926E-04 | 5.546E-06 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f_1 | focal length | position 1 | 5.14 | mm | 0.0206 | printed | TABLE-US-00021 or the text next to it |
| bf_1 | paraxial focus from the last surface of the table | position 1 | 0.53 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_1 | image height of the chief ray, magnitude | 46.0 deg, position 1 | 4.65 | mm | 0.093 | printed | TABLE-US-00021 or the text next to it |
| f_2 | focal length | position 2 | 10.01 | mm | 0.04 | printed | TABLE-US-00021 or the text next to it |
| bf_2 | paraxial focus from the last surface of the table | position 2 | 0.53 | mm | 0.006 | printed | TABLE-US-00021 or the text next to it |
| ih_2 | image height of the chief ray, magnitude | 25.4 deg, position 2 | 4.65 | mm | 0.093 | printed | TABLE-US-00021 or the text next to it |
| f_3 | focal length | position 3 | 14.89 | mm | 0.0596 | printed | TABLE-US-00021 or the text next to it |
| bf_3 | paraxial focus from the last surface of the table | position 3 | 0.53 | mm | 0.00745 | printed | TABLE-US-00021 or the text next to it |
| ih_3 | image height of the chief ray, magnitude | 17.5 deg, position 3 | 4.65 | mm | 0.093 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, F-number,
  image height.
