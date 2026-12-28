# Camera lens, 12 elements, 83.42 mm, f/1.46

- lens: US11402608B2/table-7
- source: US11402608B2
- example: Table 7, TABLE-US-00007 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.42
- f_number: 1.46
- half_field_deg: 14.5
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 83.42 mm at f/1.46, with a half field of 14.5 degrees.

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
| 1 | -189.565 | 3 | 1.6134 / 44.3 | element 1 |
| 2 | 122.53 | 1.01 | air |  |
| 3 | 100.426 | 10.6 | 1.43875 / 95 | element 2 |
| 4 | -1550.216 | 3.14 | air |  |
| 5 | 200.965 | 5.07 | 1.883 / 40.8 | element 3 |
| 6 | 637.929 | 0.5 | air |  |
| 7 | 106.673 | 8.51 | 1.43875 / 95 | element 4 |
| 8 | -2149.801 | 23.43 | air |  |
| 9 | 46.311 | 7.31 | 1.8707 / 40.7 | element 5 |
| 10 | 93.871 | 0.3 | air |  |
| 11 | 37.788 | 10.88 | 1.43875 / 95 | element 6 |
| 12 | 213.732 | 0.93 | air |  |
| 13 | 238.884 | 2.5 | 1.673 / 38.3 | element 7 |
| 14 | 22.724 | 8.9 | air |  |
| 15 | infinity | 4.81 | air | stop |
| 16 | -42.077 | 1.3 | 1.673 / 38.3 | element 8 |
| 17 | 29.272 | 8.62 | 1.8919 / 37.1 | element 9 |
| 18 | -74.73 | 1.44 | air |  |
| 19 | -48.21 | 1.3 | 1.738 / 32.3 | element 10 |
| 20 | 34.393 | 8.38 | 1.83481 / 42.7 | element 11 |
| 21 | -63.703 | 0.25 | air |  |
| 22 | 206.484 | 3.46 | 1.6935 / 53.2 | element 12, asphere |
| 23 | -144.341 | 38.06 | air | asphere |
| 24 | infinity | 2 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.494949 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 |
|---|---|---|---|---|---|---|
| 22 | 0 | -1.01E-06 | -7.022E-09 | 7.043E-12 | -5.523E-15 | -4.109E-18 |
| 23 | 0 | 1.762E-06 | -6.4E-09 | 1.058E-11 | -6.034E-15 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.42 | mm | 0.334 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.5 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
