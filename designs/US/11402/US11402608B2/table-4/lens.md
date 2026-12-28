# Camera lens, 11 elements, 83.33 mm, f/1.46

- lens: US11402608B2/table-4
- source: US11402608B2
- example: Table 4, TABLE-US-00004 in text.md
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
| 1 | -143.184 | 3 | 1.56732 / 42.8 | element 1 |
| 2 | 101.361 | 1.53 | air |  |
| 3 | 106.983 | 8.95 | 1.43875 / 95 | element 2 |
| 4 | 806.223 | 2.83 | air |  |
| 5 | 225.248 | 4.81 | 1.95375 / 32.3 | element 3 |
| 6 | 792.108 | 0.5 | air |  |
| 7 | 96.169 | 10.83 | 1.43875 / 95 | element 4 |
| 8 | -270.74 | 23.6 | air |  |
| 9 | 50.974 | 7.99 | 1.883 / 40.8 | element 5 |
| 10 | 112.036 | 0.3 | air |  |
| 11 | 35.626 | 11.15 | 1.43875 / 95 | element 6 |
| 12 | 227.304 | 1.13 | air |  |
| 13 | 268.804 | 3.12 | 1.673 / 38.3 | element 7 |
| 14 | 22.716 | 9.42 | air |  |
| 15 | infinity | 5.7 | air | stop |
| 16 | -38.353 | 1.3 | 1.64769 / 33.8 | element 8 |
| 17 | 32.259 | 13.18 | 1.883 / 40.8 | element 9 |
| 18 | -60.377 | 2 | 1.5927 / 35.3 | element 10 |
| 19 | -128.239 | 0.39 | air |  |
| 20 | 331.687 | 4.04 | 1.72903 / 54 | element 11, asphere |
| 21 | -78.431 | 37.97 | air | asphere |
| 22 | infinity | 2 | 1.51633 / 64.1 |  |
| 23 | infinity | 0.501102 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 20 | 0 | -1.321E-06 | -4.141E-09 | 3.165E-12 | 4.443E-15 | -1.468E-17 |
| 21 | 0 | 8.709E-07 | -5.206E-09 | 1.132E-11 | -9.868E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.33 | mm | 0.333 | printed | TABLE-US-00004 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00004 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00004 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
