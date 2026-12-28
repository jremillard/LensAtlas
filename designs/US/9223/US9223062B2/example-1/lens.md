# Miniature camera lens, 4 elements, 2.89 mm, f/2.24

- lens: US9223062B2/example-1
- source: US9223062B2
- example: Example 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 4
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.89
- f_number: 2.24
- half_field_deg: 37.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 4 elements and
8 aspheric surfaces. The focal length is 2.89 mm at f/2.24, with a half field of 37.7 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 37.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.1 | air | stop in the patent, stop |
| 2 | 1.344 | 0.527 | 1.5346 / 56.16 | 1 in the patent, element 1, asphere |
| 3 | -3.346 | 0.034 | air | 2 in the patent, asphere |
| 4 | -4.924 | 0.3 | 1.6142 / 25.58 | 3 in the patent, element 2, asphere |
| 5 | 3.059 | 0.56 | air | 4 in the patent, asphere |
| 6 | -3.821 | 0.613 | 1.5346 / 56.16 | 5 in the patent, element 3, asphere |
| 7 | -0.763 | 0.036 | air | 6 in the patent, asphere |
| 8 | 4.343 | 0.4 | 1.5346 / 56.16 | 7 in the patent, element 4, asphere |
| 9 | 0.662 | 0.25 | air | 8 in the patent, asphere |
| 10 | infinity | 0.21 | 1.5168 / 64.2 | 9 in the patent |
| 11 | infinity | 0.623 | air | 10 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.2548 | -2.698E-02 | 1.23E-01 | -9.851E-01 | 2.014E+00 | -1.795E+00 | 0 | 0 |
| 3 | 0 | 4.854E-01 | -2.371E+00 | 6.115E+00 | -8.047E+00 | 3.937E+00 | 0 | 0 |
| 4 | 0 | 5.673E-01 | -2.206E+00 | 5.654E+00 | -6.81E+00 | 3.226E+00 | 0 | 0 |
| 5 | -0.05764 | 2.529E-01 | -3.346E-01 | 3.421E-01 | 5.099E-01 | -5.118E-01 | 0 | 0 |
| 6 | -6.591 | 1.852E-01 | -4.928E-01 | 1.15E+00 | -1.997E+00 | 1.814E+00 | -6.96E-01 | -6.412E-04 |
| 7 | -4.975 | -4.839E-02 | 1.048E-03 | 6.438E-02 | 4.744E-03 | -7.52E-02 | 5.174E-02 | -1.145E-02 |
| 8 | 0 | -3.259E-01 | 1.192E-01 | 9.796E-03 | -6.506E-03 | -3.045E-03 | 1.42E-03 | -1.477E-04 |
| 9 | -5.729 | -1.906E-01 | 1.192E-01 | -6.064E-02 | 1.92E-02 | -3.355E-03 | 1.696E-04 | 1.817E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.89 | mm | 0.0116 | printed | TABLE-US-00001 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.7 deg | 2.26 | mm | 0.0452 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: half field, image
  height.
