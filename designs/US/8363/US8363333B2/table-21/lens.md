# Camera lens, 12 elements, 60.76 mm, f/2.9

- lens: US8363333B2/table-21
- source: US8363333B2
- example: Table 21, TABLE-US-00021 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 60.76
- f_number: 2.9
- half_field_deg: 19.4
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 12
elements and 2 aspheric surfaces. The focal length is 60.76 mm at f/2.9, with a half field of 19.4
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
| 1 | 44.299 | 1.5 | 1.8208 / 42.7 | element 1 |
| 2 | 25.912 | 3.783 | air | asphere |
| 3 | 80.43 | 4.143 | 1.72916 / 54.7 | element 2 |
| 4 | -91.355 | 0.1 | air |  |
| 5 | 94.26 | 2.302 | 1.60311 / 60.7 | element 3 |
| 6 | 323.327 | 2.5 | air |  |
| 7 | 82.011 | 1.5 | 1.58267 / 46.6 | element 4 |
| 8 | 23.851 | 5.349 | air |  |
| 9 | -26.712 | 1.5 | 1.70154 / 41.2 | element 5 |
| 10 | 24.642 | 8.404 | 1.8061 / 40.7 | element 6 |
| 11 | -28.553 | 15.019 | air |  |
| 12 | infinity | 16.08 | air | stop |
| 13 | 131.268 | 3.671 | 1.497 / 81.6 | element 7 |
| 14 | -45.191 | 0.1 | air |  |
| 15 | 42.81 | 5.274 | 1.60311 / 60.7 | element 8 |
| 16 | -39.214 | 1.5 | 1.84666 / 23.8 | element 9 |
| 17 | -136.258 | 1.809 | air |  |
| 18 | 58.12 | 1.5 | 1.6935 / 53.2 | element 10, asphere |
| 19 | 21.01 | 4.458 | air |  |
| 20 | 100 | 1.5 | 1.7725 / 49.6 | element 11 |
| 21 | 40.457 | 1.717 | air |  |
| 22 | 27.706 | 2.406 | 1.80518 / 25.5 | element 12 |
| 23 | 39.459 | 39.566004 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 2 | 0 | 4.709E-06 | -6.964E-10 | 3.503E-11 | -1.789E-14 |
| 18 | 0 | -9.601E-07 | -1.336E-08 | 9.001E-11 | -2.465E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 60.76 | mm | 0.243 | printed | TABLE-US-00021 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 39.57 | mm | 0.158 | printed | TABLE-US-00021 or the text next to it |
| ih | image height of the chief ray, magnitude | 19.4 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
