# Camera lens, 13 elements, 87.8 mm, f/2.9

- lens: US8363333B2/table-1
- source: US8363333B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 13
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

A camera lens by Pentax Ricoh Imaging Company, Ltd. from the patent "Macro lens system". It has 13
elements and one aspheric surface. The focal length is 87.8 mm at f/2.9, with a half field of 21.5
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
| 1 | 55.123 | 2.8 | 1.83481 / 42.7 | element 1 |
| 2 | 32.887 | 0.2 | 1.52972 / 42.7 | element 2 |
| 3 | 33.171 | 15.376 | air | asphere |
| 4 | 699.593 | 4.885 | 1.72916 / 54.7 | element 3 |
| 5 | -111.36 | 0.598 | air |  |
| 6 | 64.628 | 5.547 | 1.60311 / 60.7 | element 4 |
| 7 | 712.985 | 4 | air |  |
| 8 | 5081.191 | 1.8 | 1.56384 / 60.8 | element 5 |
| 9 | 41.787 | 8.561 | air |  |
| 10 | -46.495 | 2.864 | 1.70154 / 41.2 | element 6 |
| 11 | 46.802 | 12.662 | 1.83481 / 42.7 | element 7 |
| 12 | -47.158 | 16.653 | air |  |
| 13 | infinity | 30.475 | air | stop |
| 14 | 227.574 | 5.068 | 1.497 / 81.6 | element 8 |
| 15 | -69.143 | 0.1 | air |  |
| 16 | 71.76 | 6.853 | 1.58913 / 61.2 | element 9 |
| 17 | -66.74 | 3.588 | 1.84666 / 23.8 | element 10 |
| 18 | -825.523 | 2.5 | air |  |
| 19 | 209.91 | 2.579 | 1.72342 / 38 | element 11 |
| 20 | 44.996 | 2.602 | air |  |
| 21 | 130.425 | 1.9 | 1.60311 / 60.7 | element 12 |
| 22 | 49.011 | 2.134 | air |  |
| 23 | 50.187 | 4.266 | 1.80518 / 25.5 | element 13 |
| 24 | 132.716 | 67.930463 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 |
|---|---|---|---|---|
| 3 | 0 | 3.35E-07 | 1.236E-11 | -2.339E-13 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 87.8 | mm | 0.351 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 67.93 | mm | 0.272 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 21.5 deg | 34.85 | mm | 0.697 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
