# Camera lens, 12 elements, 89.52 mm, f/2.9

- lens: US8363333B2/table-9
- source: US8363333B2
- example: Table 9, TABLE-US-00009 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 89.52
- f_number: 2.9
- half_field_deg: 21.1
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 12
elements and one aspheric surface. The focal length is 89.52 mm at f/2.9, with a half field of 21.1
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
- Half field: 21.1 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 62.821 | 3.3 | 1.80139 / 45.5 | element 1 |
| 2 | 36.034 | 11.412 | air | asphere |
| 3 | 339.159 | 5.307 | 1.72916 / 54.7 | element 2 |
| 4 | -125.685 | 3.212 | air |  |
| 5 | 78.475 | 5.315 | 1.60311 / 60.7 | element 3 |
| 6 | -6700.464 | 4 | air |  |
| 7 | 3268.564 | 1.9 | 1.56883 / 56 | element 4 |
| 8 | 41.96 | 8.059 | air |  |
| 9 | -49.199 | 4.99 | 1.70154 / 41.2 | element 5 |
| 10 | 45.823 | 13.058 | 1.83481 / 42.7 | element 6 |
| 11 | -50.103 | 18.019 | air |  |
| 12 | infinity | 31.162 | air | stop |
| 13 | 216.108 | 5.019 | 1.497 / 81.6 | element 7 |
| 14 | -71.779 | 0.1 | air |  |
| 15 | 74.031 | 6.864 | 1.60311 / 60.7 | element 8 |
| 16 | -69.998 | 3.256 | 1.84666 / 23.8 | element 9 |
| 17 | -837.79 | 2.5 | air |  |
| 18 | 172.777 | 1.9 | 1.72342 / 38 | element 10 |
| 19 | 41.56 | 2.779 | air |  |
| 20 | 117.629 | 1.9 | 1.60311 / 60.7 | element 11 |
| 21 | 50.196 | 1.85 | air |  |
| 22 | 47.851 | 4.587 | 1.80518 / 25.5 | element 12 |
| 23 | 117.265 | 69.773009 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 2 | 0 | 4.551E-07 | -5.499E-11 | 1.475E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 89.52 | mm | 0.358 | printed | TABLE-US-00009 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 69.78 | mm | 0.279 | printed | TABLE-US-00009 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.1 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00009 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
