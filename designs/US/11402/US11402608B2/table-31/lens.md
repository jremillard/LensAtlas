# Camera lens, 12 elements, 82.88 mm, f/1.45

- lens: US11402608B2/table-31
- source: US11402608B2
- example: Table 31, TABLE-US-00031 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 82.88
- f_number: 1.45
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 82.88 mm at f/1.45, with a half field of 14.6 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 16.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -108.304 | 2.7 | 1.6134 / 44.3 | element 1 |
| 2 | 103.832 | 0.95 | air |  |
| 3 | 104.469 | 11.5 | 1.8919 / 37.1 | element 2 |
| 4 | -320.78 | 2.7 | air |  |
| 5 | -190.064 | 2 | 1.6134 / 44.3 | element 3 |
| 6 | 106.668 | 11.99 | 1.43875 / 95 | element 4 |
| 7 | -146.964 | 0.5 | air |  |
| 8 | 102.493 | 9.6 | 1.43875 / 95 | element 5 |
| 9 | -272.102 | 21.9 | air |  |
| 10 | 52.311 | 6.03 | 1.8707 / 40.7 | element 6 |
| 11 | 100.068 | 0.98 | air |  |
| 12 | 31.768 | 10.68 | 1.43875 / 95 | element 7 |
| 13 | 124.059 | 1.31 | air |  |
| 14 | 111.227 | 2 | 1.65412 / 39.7 | element 8 |
| 15 | 22.49 | 9.45 | air |  |
| 16 | infinity | 6.2 | air | stop |
| 17 | -35.054 | 1.6 | 1.64769 / 33.8 | element 9 |
| 18 | 40.846 | 11.57 | 1.8707 / 40.7 | element 10 |
| 19 | -39.317 | 1.6 | 1.5927 / 35.3 | element 11 |
| 20 | -87.219 | 1.47 | air |  |
| 21 | 1412.475 | 3.41 | 1.7645 / 49.1 | element 12, asphere |
| 22 | -102.648 | 37.87 | air | asphere |
| 23 | infinity | 2 | 1.51633 / 64.1 |  |
| 24 | infinity | 0.500814 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 21 | 0 | -3.453E-07 | 5.443E-10 | -1.265E-11 | 0 |
| 22 | 0 | 1.248E-06 | -2.408E-09 | -6.832E-13 | -1.549E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 82.88 | mm | 0.332 | printed | TABLE-US-00031 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00031 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.6 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00031 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
