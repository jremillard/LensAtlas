# Camera lens, 12 elements, 83.33 mm, f/1.46

- lens: US11402608B2/table-28
- source: US11402608B2
- example: Table 28, TABLE-US-00028 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 83.33
- f_number: 1.46
- half_field_deg: 14.6
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by RICOH COMPANY, LTD. from the patent "Imaging lens system". It has 12 elements and 2
aspheric surfaces. The focal length is 83.33 mm at f/1.46, with a half field of 14.6 degrees.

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
- Half field: 14.6 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -166.238 | 3 | 1.51742 / 52.4 | element 1 |
| 2 | 159.56 | 0.8 | air |  |
| 3 | 116.386 | 7.84 | 1.43875 / 95 | element 2 |
| 4 | 669.523 | 8.39 | air |  |
| 5 | 248.804 | 6 | 1.497 / 81.6 | element 3 |
| 6 | -4044.405 | 0.5 | air |  |
| 7 | 96.577 | 8.97 | 1.43875 / 95 | element 4 |
| 8 | -2303.647 | 24.01 | air |  |
| 9 | 50.992 | 6.4 | 1.8707 / 40.7 | element 5 |
| 10 | 104.951 | 0.3 | air |  |
| 11 | 33.667 | 11.4 | 1.43875 / 95 | element 6 |
| 12 | 160.21 | 1.44 | air |  |
| 13 | 159.314 | 2 | 1.673 / 38.2 | element 7 |
| 14 | 22.145 | 9.17 | air |  |
| 15 | infinity | 4.88 | air | stop |
| 16 | -41.308 | 1.3 | 1.673 / 38.2 | element 8 |
| 17 | 29.149 | 8.95 | 1.8919 / 37.1 | element 9 |
| 18 | -65.075 | 1.58 | air |  |
| 19 | -42.277 | 1.3 | 1.738 / 32.3 | element 10 |
| 20 | 37.625 | 8.12 | 1.83481 / 42.7 | element 11 |
| 21 | -54.553 | 0.25 | air |  |
| 22 | 304.201 | 3.09 | 1.7432 / 49.3 | element 12, asphere |
| 23 | -192.349 | 37.97 | air | asphere |
| 24 | infinity | 2 | 1.51633 / 64.1 |  |
| 25 | infinity | 0.50317 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 22 | 0 | -9.606E-07 | -5.537E-09 | 4.655E-12 | 5.584E-15 |
| 23 | 0 | 1.495E-06 | -5.883E-09 | 1.234E-11 | 4.457E-16 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 83.33 | mm | 0.333 | printed | TABLE-US-00028 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 0.5 | mm | 0.051 | printed | TABLE-US-00028 or the text next to it |
| ih | image height of the chief ray, magnitude | 14.6 deg | 21.64 | mm | 0.433 | printed | TABLE-US-00028 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
