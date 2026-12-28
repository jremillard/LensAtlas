# Camera lens, 12 elements, 12.529 mm, f/1.58

- lens: US9239452B2/example-6
- source: US9239452B2
- example: Example 6, TABLE-US-00021 in text.md
- type: camera lens
- elements: 12
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 12.529
- f_number: 1.58
- half_field_deg: 20.44
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Variable magnification optical system and
imaging apparatus". It has 12 elements and 2 aspheric surfaces. The focal length is 12.529 mm at
f/1.58, with a half field of 20.44 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: surface 11.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 20.44 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 78.727 | 4.387 | 1.497 / 81.6 | element 1 |
| 2 | -332.732 | 0.1 | air |  |
| 3 | 30.485 | 1.4 | 1.80518 / 25.4 | element 2 |
| 4 | 23 | 6.8 | 1.497 / 81.6 | element 3 |
| 5 | 164.276 | 4.831 | air |  |
| 6 | -80.98 | 1 | 1.60562 / 43.7 | element 4 |
| 7 | 11.585 | 3.6 | air |  |
| 8 | -26.317 | 1.6 | 1.51742 / 52.4 | element 5 |
| 9 | 13.913 | 3 | 1.84666 / 23.8 | element 6 |
| 10 | 66.148 | 22.563 | air |  |
| 11 | infinity | 1 | air | stop |
| 12 | 19.28 | 8.1 | 1.48563 / 85.2 | element 7 |
| 13 | -9.2 | 1 | 1.48749 / 70.2 | element 8 |
| 14 | -26.553 | 0.549 | air |  |
| 15 | -17.471 | 0.8 | 1.64769 / 33.8 | element 9 |
| 16 | -47.226 | 7.714 | air |  |
| 17 | 12.543 | 6.5 | 1.56865 / 58.6 | element 10, asphere |
| 18 | -21.43 | 2.56 | air | asphere |
| 19 | -18.96 | 1.211 | 1.69895 / 30.1 | element 11 |
| 20 | 10.17 | 0.847 | air |  |
| 21 | 12.543 | 4 | 1.7859 / 44.2 | element 12 |
| 22 | -59.626 | 8 | air |  |
| 23 | infinity | 1.5 | 1.51633 / 64.1 |  |
| 24 | infinity | 1.736 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 17 | -0.11511 | -1.019E-05 | 8.53E-08 | -3.145E-11 | -9.779E-15 | -1.489E-18 | -8.572E-23 | 3.513E-26 |
| 18 | 0.09396 | 9.87E-05 | -2.35E-07 | -1.777E-11 | 4.694E-15 | 2.46E-18 | 7.589E-22 | 1.948E-25 |

| surface | A18 |
|---|---|
| 17 | 1.906E-29 |
| 18 | 4.604E-29 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 12.529 | mm | 0.0501 | printed | TABLE-US-00021 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
