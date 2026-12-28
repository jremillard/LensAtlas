# Camera lens, 12 elements, 35.018 mm, f/1.8

- lens: US9851530B2/example-1
- source: US9851530B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 35.018
- f_number: 1.8
- half_field_deg: 13.3
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Imaging lens and imaging apparatus". It has
12 elements with spherical surfaces only. The focal length is 35.018 mm at f/1.8, with a half field
of 13.3 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).

## System

- Object at infinity.
- Stop: surface 7.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 13.3 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 96.55758 | 3.152 | 1.72916 / 54.68 | element 1 |
| 2 | -192.45325 | 0.1 | air |  |
| 3 | 28.23376 | 4.308 | 1.80518 / 25.42 | element 2 |
| 4 | 15.68154 | 3.142 | air |  |
| 5 | 16.9414 | 3.148 | 1.91999 / 19 | element 3 |
| 6 | 19.78374 | 4.588 | air |  |
| 7 | infinity | 3.509 | air | stop |
| 8 | -25.31788 | 0.888 | 1.71247 / 29.38 | element 4 |
| 9 | 200.57373 | 3.61 | air |  |
| 10 | -12.47483 | 0.519 | 1.87547 / 21.23 | element 5 |
| 11 | -190.84226 | 5.205 | 1.74062 / 53.94 | element 6 |
| 12 | -16.77576 | 0.1 | air |  |
| 13 | -133.79642 | 3.93 | 2.00272 / 19.32 | element 7 |
| 14 | -27.59366 | 8.702 | air |  |
| 15 | 33.22955 | 6.644 | 1.497 / 81.61 | element 8 |
| 16 | -38.33609 | 0.962 | 1.80738 / 47.26 | element 9 |
| 17 | -121.46428 | 16.682 | air |  |
| 18 | 36.16521 | 3.266 | 2.00001 / 24.06 | element 10 |
| 19 | 19.26489 | 6.005 | 1.497 / 81.54 | element 11 |
| 20 | -585.2393 | 2 | air |  |
| 21 | 59.19452 | 3 | 1.516 / 64.38 | element 12 |
| 22 | 376.25883 | 2 | air |  |
| 23 | infinity | 1 | 1.51633 / 64.14 |  |
| 24 | infinity | 14.238 | air | to the image |

Materials are index / Abbe number.

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 35.018 | mm | 0.14 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
