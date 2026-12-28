# Camera lens, 13 elements, 91.9 mm, f/2.9

- lens: US8363333B2/table-12
- source: US8363333B2
- example: Table 12, TABLE-US-00012 in text.md
- type: camera lens
- elements: 13
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 91.9
- f_number: 2.9
- half_field_deg: 20.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 13
elements and 2 aspheric surfaces. The focal length is 91.9 mm at f/2.9, with a half field of 20.6
degrees.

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
- Half field: 20.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 58.538 | 4.1 | 1.7859 / 44.2 | element 1 |
| 2 | 35.594 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 33.72 | 13.488 | air | asphere |
| 4 | 208.24 | 6.492 | 1.72916 / 54.7 | element 3 |
| 5 | -129.319 | 0.1 | air |  |
| 6 | 67.597 | 5.067 | 1.60311 / 60.7 | element 4 |
| 7 | 284.751 | 4 | air |  |
| 8 | 247.385 | 1.9 | 1.58636 / 60.9 | element 5, asphere |
| 9 | 38.19 | 11.642 | air |  |
| 10 | -46.784 | 3.5 | 1.70154 / 41.2 | element 6 |
| 11 | 50.798 | 12 | 1.83481 / 42.7 | element 7 |
| 12 | -48.366 | 16.732 | air |  |
| 13 | infinity | 29.388 | air | stop |
| 14 | 184.388 | 5.106 | 1.497 / 81.6 | element 8 |
| 15 | -70.955 | 0.1 | air |  |
| 16 | 69.827 | 7.101 | 1.60311 / 60.7 | element 9 |
| 17 | -66.871 | 3.109 | 1.84666 / 23.8 | element 10 |
| 18 | -1195.434 | 2.5 | air |  |
| 19 | 237.947 | 1.9 | 1.72342 / 38 | element 11 |
| 20 | 43.093 | 3.074 | air |  |
| 21 | 188.099 | 1.9 | 1.6516 / 58.4 | element 12 |
| 22 | 52.498 | 2.003 | air |  |
| 23 | 51.712 | 4.796 | 1.80518 / 25.5 | element 13 |
| 24 | 199.918 | 68.529043 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 3 | 0 | 7.228E-07 | -9.532E-11 | 4.014E-13 | -3.39E-16 |
| 8 | 0 | 7.363E-07 | 3.207E-10 | 8.214E-13 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 91.9 | mm | 0.368 | printed | TABLE-US-00012 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 68.53 | mm | 0.274 | printed | TABLE-US-00012 or the text next to it |
| ih | image height of the chief ray, magnitude | 20.6 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00012 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
