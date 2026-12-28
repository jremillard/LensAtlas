# Camera lens, 11 elements, 83.33 mm, f/1.46

- lens: US11402608B2/table-1
- source: US11402608B2
- example: Table 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 11
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.33
- f_number: 1.46
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 11 elements and 2
aspheric surfaces. The focal length is 83.33 mm at f/1.46, with a half field of 14.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 15.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 14.5 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -147.744 | 3 | 1.6134 / 44.3 | element 1 |
| 2 | 111.331 | 1.5 | air |  |
| 3 | 117.598 | 7.46 | 1.43875 / 95 | element 2 |
| 4 | 1219.409 | 2 | air |  |
| 5 | 210.888 | 6.26 | 1.8919 / 37.1 | element 3 |
| 6 | 1594.059 | 0.5 | air |  |
| 7 | 96.924 | 10.45 | 1.43875 / 95 | element 4 |
| 8 | -302.032 | 26.68 | air |  |
| 9 | 50.644 | 7.51 | 1.8707 / 40.7 | element 5 |
| 10 | 107.717 | 0.3 | air |  |
| 11 | 34.996 | 10.97 | 1.43875 / 95 | element 6 |
| 12 | 221.948 | 1.3 | air |  |
| 13 | 259.438 | 3.06 | 1.673 / 38.3 | element 7 |
| 14 | 22.654 | 8.88 | air |  |
| 15 | infinity | 5.12 | air | stop |
| 16 | -38.068 | 1.3 | 1.64769 / 33.8 | element 8 |
| 17 | 29.772 | 12.73 | 1.8707 / 40.7 | element 9 |
| 18 | -50.288 | 2 | 1.5927 / 35.3 | element 10 |
| 19 | -131.642 | 0.26 | air |  |
| 20 | 281.928 | 3.86 | 1.7645 / 49.1 | element 11, asphere |
| 21 | -91.708 | 37.97 | air | asphere |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.497371 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | -1.227E-06 | -4.331E-09 | -9.893E-13 | 9.429E-15 | -9.391E-18 |
| 21 | 0 | 1.03E-06 | -4.435E-09 | 3.861E-12 | 5.68E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.33 | mm | 0.333 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
