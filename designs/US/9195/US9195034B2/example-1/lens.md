# Camera lens, 14 elements, 1 mm, f/1.7

- lens: US9195034B2/example-1
- source: US9195034B2
- example: Example 1, TABLE-US-00001 in text.md
- type: camera lens
- elements: 14
- surfaces: sphere, odd asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1
- f_number: 1.7
- half_field_deg: 42.35
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by FUJIFILM Corporation from the patent "Lens for projection and projection-type
display apparatus". It has 14 elements and 2 aspheric surfaces. The focal length is 1 mm at f/1.7,
with a half field of 42.35 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not marked. Surface 12 is the only plane surface in air, so it is taken as the stop.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 42.35 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -5.5311 | 0.5422 | 1.491 / 57.58 | element 1, asphere |
| 2 | -32.4914 | 0.513 | air | asphere |
| 3 | 6.0708 | 0.1782 | 1.618 / 63.33 | element 2 |
| 4 | 1.6963 | 1.2148 | air |  |
| 5 | -3.8201 | 0.172 | 1.7725 / 49.6 | element 3 |
| 6 | 4.3042 | 1.1666 | air |  |
| 7 | 10.8345 | 0.1324 | 1.7552 / 27.51 | element 4 |
| 8 | 3.1059 | 1.3386 | 1.70154 / 41.24 | element 5 |
| 9 | -5.635 | 1.032 | air |  |
| 10 | 4.8471 | 0.8598 | 1.62041 / 60.29 | element 6 |
| 11 | -10.3419 | 1.649 | air |  |
| 12 | infinity | 1.5917 | air | stop |
| 13 | -1.9706 | 0.0774 | 1.7725 / 49.6 | element 7 |
| 14 | 5.0543 | 0.0662 | air |  |
| 15 | 3.0076 | 0.4953 | 1.56732 / 42.82 | element 8 |
| 16 | -2.5364 | 0.3801 | air |  |
| 17 | 7.4621 | 0.6971 | 1.48749 / 70.23 | element 9 |
| 18 | -1.6557 | 0.0115 | air |  |
| 19 | -1.6244 | 0.117 | 1.7725 / 49.6 | element 10 |
| 20 | 2.8965 | 0.6659 | 1.497 / 81.54 | element 11 |
| 21 | -2.9107 | 0.031 | air |  |
| 22 | 8.0375 | 0.7134 | 1.497 / 81.54 | element 12 |
| 23 | -2.5409 | 0.1162 | 1.84666 / 23.78 | element 13 |
| 24 | -3.8526 | 0.0309 | air |  |
| 25 | 4.1028 | 0.572 | 1.58913 / 61.14 | element 14 |
| 26 | -10.8189 | 1.1967 | air |  |
| 27 | infinity | 2.2461 | 1.51633 / 64.14 |  |
| 28 | infinity | 0.000379 | air | to the image |

Materials are index / Abbe number.

| surface | K | A3 | A4 | A5 | A6 | A7 | A8 | A9 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.2 | 2.95993E-02 | 3.74615E-02 | -1.52541E-02 | 1.11742E-03 | 4.54349E-04 | -3.14255E-05 | -1.27594E-05 |
| 2 | -3.79783 | 3.55802E-02 | 1.91176E-02 | -2.95152E-03 | -1.49329E-03 | -2.34012E-04 | 2.50886E-05 | 2.46782E-05 |

| surface | A10 | A11 | A12 |
|---|---|---|---|
| 1 | -1.02978E-07 | 1.82386E-07 | 1.39431E-08 |
| 2 | 4.20409E-06 | 8.03895E-07 | -5.64113E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1 | mm | 0.051 | printed | TABLE-US-00001 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.678 | mm | 0.0107 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 42.35 deg | 0.906 | mm | 0.0181 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height, conic
  constants.
