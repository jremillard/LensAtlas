# Camera lens, 12 elements, 60.82 mm, f/2.9

- lens: US8363333B2/table-18
- source: US8363333B2
- example: Table 18, TABLE-US-00018 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.82
- f_number: 2.9
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 12
elements and one aspheric surface. The focal length is 60.82 mm at f/2.9, with a half field of 19.4
degrees.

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
- Half field: 19.4 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 42.576 | 1.224 | 1.8208 / 42.7 | element 1 |
| 2 | 25.532 | 4.063 | air | asphere |
| 3 | 80.703 | 4.43 | 1.72916 / 54.7 | element 2 |
| 4 | -79.909 | 0.218 | air |  |
| 5 | 123.519 | 2.415 | 1.60311 / 60.7 | element 3 |
| 6 | -2577.765 | 3.204 | air |  |
| 7 | 117.431 | 1.557 | 1.54814 / 45.8 | element 4 |
| 8 | 23.18 | 5.796 | air |  |
| 9 | -26.154 | 1.5 | 1.70154 / 41.2 | element 5 |
| 10 | 25.041 | 8.421 | 1.8061 / 40.7 | element 6 |
| 11 | -27.642 | 12.651 | air |  |
| 12 | infinity | 15.813 | air | stop |
| 13 | 107.579 | 3.667 | 1.497 / 81.6 | element 7 |
| 14 | -45.015 | 0.1 | air |  |
| 15 | 43.03 | 4.989 | 1.60311 / 60.7 | element 8 |
| 16 | -39.811 | 1.647 | 1.84666 / 23.8 | element 9 |
| 17 | -162.408 | 1.5 | air |  |
| 18 | 95.461 | 1.5 | 1.7433 / 49.2 | element 10 |
| 19 | 20.135 | 3.075 | air |  |
| 20 | 256.417 | 1.5 | 1.6398 / 34.6 | element 11 |
| 21 | 67.162 | 0.129 | air |  |
| 22 | 27.136 | 2.762 | 1.80518 / 25.5 | element 12 |
| 23 | 47.599 | 42.336382 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.813E-06 | 3.006E-09 | 4.575E-12 | 3.57E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.82 | mm | 0.243 | printed | TABLE-US-00018 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 42.34 | mm | 0.169 | printed | TABLE-US-00018 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.4 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00018 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
