# Camera lens, 14 elements, 87.8 mm, f/2.9

- lens: US8363333B2/table-4
- source: US8363333B2
- example: Table 4, TABLE-US-00004 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 87.8
- f_number: 2.9
- half_field_deg: 21.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 14
elements and 2 aspheric surfaces. The focal length is 87.8 mm at f/2.9, with a half field of 21.5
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
- Half field: 21.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 60.691 | 2.8 | 1.83481 / 42.7 | element 1 |
| 2 | 34.055 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 34.313 | 11.74 | air | asphere |
| 4 | 392.42 | 4.85 | 1.72916 / 54.7 | element 3 |
| 5 | -142.5 | 3.94 | air |  |
| 6 | 79.022 | 5.74 | 1.60311 / 60.7 | element 4 |
| 7 | -369.6 | 5.04 | air |  |
| 8 | -3173.773 | 1.8 | 1.56384 / 60.8 | element 5 |
| 9 | 43 | 8.29 | air |  |
| 10 | -46.311 | 2.5 | 1.70154 / 41.2 | element 6 |
| 11 | 46.311 | 12.26 | 1.83481 / 42.7 | element 7 |
| 12 | -46.311 | 17.3 | air |  |
| 13 | infinity | 31.32 | air | stop |
| 14 | 181.168 | 5.17 | 1.497 / 81.6 | element 8 |
| 15 | -71.4 | 0.1 | air |  |
| 16 | 71.4 | 6.69 | 1.58913 / 61.2 | element 9 |
| 17 | -71.4 | 2.59 | 1.84666 / 23.8 | element 10 |
| 18 | -2264.952 | 2.5 | air |  |
| 19 | 104.493 | 0.2 | 1.52972 / 42.7 | element 11, asphere |
| 20 | 78.389 | 1.9 | 1.72342 / 38 | element 12 |
| 21 | 41.3 | 3.31 | air |  |
| 22 | 200.336 | 1.9 | 1.60311 / 60.7 | element 13 |
| 23 | 50.922 | 1.83 | air |  |
| 24 | 47.859 | 4 | 1.80518 / 25.5 | element 14 |
| 25 | 98.79 | 67.962908 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 4.167E-07 | -6.2E-11 | -2.212E-13 |
| 19 | 0 | -4.069E-07 | 3.096E-10 | -9.349E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.8 | mm | 0.351 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.96 | mm | 0.272 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.5 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
