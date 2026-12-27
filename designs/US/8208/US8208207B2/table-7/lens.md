# Miniature camera lens, 6 elements, 4.17 mm

- lens: US8208207B2/table-7
- source: US8208207B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.17
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Hoya Corporation from the patent "Zoom lens system". It has 6 elements
and 9 aspheric surfaces. The focal length is 4.17 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 67.936 | 0.6 | 1.85135 / 40.1 | element 1, asphere |
| 2 | 4.707 | 1.517 | air | asphere |
| 3 | 6.671 | 1.402 | 2.00178 / 19.3 | element 2, asphere |
| 4 | 10.441 | 13.72 | air | asphere |
| 5 | infinity | 0 | air | stop |
| 6 | 4.927 | 1.783 | 1.61881 / 63.8 | element 3, asphere |
| 7 | -12.057 | 0.1 | air | asphere |
| 8 | 3.791 | 1.051 | 1.4971 / 81.6 | element 4, asphere |
| 9 | 9.448 | 0.6 | 2.001 / 29.1 | element 5 |
| 10 | 2.919 | 2.885 | air |  |
| 11 | 41.467 | 1.597 | 1.54358 / 55.7 | element 6, asphere |
| 12 | -13.174 | 1.975 | air | asphere |
| 13 | infinity | 0.3 | 1.5168 / 64.2 |  |
| 14 | infinity | 0.51 | air |  |
| 15 | infinity | 0.5 | 1.5168 / 64.2 |  |
| 16 | infinity | 0.589589 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | 0 | 1.182E-05 | 3.958E-05 | -1.687E-06 | 2.026E-08 |
| 2 | 0 | -1.613E-03 | 4.409E-05 | 6.701E-06 | -4.133E-07 |
| 3 | 0 | -1.543E-03 | -7.977E-05 | 8.537E-06 | -2.111E-07 |
| 4 | 0 | -1.167E-03 | -9.982E-05 | 9.934E-06 | -2.712E-07 |
| 6 | 0 | -8.745E-04 | -9.255E-05 | 2.505E-06 | 0 |
| 7 | 0 | -2.101E-04 | 3.196E-05 | 0 | 0 |
| 8 | 0 | -1.403E-03 | 1.742E-05 | 5.717E-06 | 0 |
| 11 | 0 | 5.228E-04 | -5.419E-05 | -1.733E-06 | 0 |
| 12 | 0 | 1.016E-03 | -9.574E-05 | -1.942E-07 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.17 | mm | 0.0167 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.59 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
