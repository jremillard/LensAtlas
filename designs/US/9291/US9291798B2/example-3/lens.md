# Miniature camera lens, 6 elements, 6.765 mm, f/2.4

- lens: US9291798B2/example-3
- source: US9291798B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.765
- f_number: 2.4
- half_field_deg: 41.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 6.765 mm at f/2.4, with a half field of 41.2 degrees.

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
- Half field: 41.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.185 | air | stop |
| 2 | 4.045 | 1.107 | 1.5438 / 55.57 | element 1, asphere |
| 3 | -9.409 | 0.092 | air | asphere |
| 4 | 27.849 | 0.5 | 1.6142 / 25.58 | element 2, asphere |
| 5 | 4.146 | 0.664 | air | asphere |
| 6 | 9.263 | 0.71 | 1.5346 / 56.16 | element 3, asphere |
| 7 | 37.916 | 0.583 | air | asphere |
| 8 | -4 | 1.32 | 1.5346 / 56.16 | element 4, asphere |
| 9 | -2.016 | 0.053 | air | asphere |
| 10 | 12.018 | 0.79 | 1.6142 / 25.58 | element 5, asphere |
| 11 | 5.129 | 0.626 | air | asphere |
| 12 | 5.903 | 1.045 | 1.5346 / 56.16 | element 6, asphere |
| 13 | 2.44 | 0.7 | air | asphere |
| 14 | infinity | 0.3 | 1.564 / 51.3 |  |
| 15 | infinity | 0.778 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | -2.321E-03 | -1.169E-03 | 1.335E-04 | -1.753E-04 | 0 | 0 | 0 |
| 3 | 0 | 1.017E-02 | -5.693E-03 | -9.045E-04 | 2.848E-04 | 0 | 0 | 0 |
| 4 | 0 | 2.905E-03 | 7.463E-04 | -2.813E-03 | 6.371E-04 | 0 | 0 | 0 |
| 5 | 0 | -1.319E-02 | 6.718E-03 | -2.27E-03 | 3.063E-04 | 0 | 0 | 0 |
| 6 | 0 | -1.643E-02 | 7.583E-04 | -4.596E-04 | 1.284E-04 | 0 | 0 | 0 |
| 7 | 0 | -8.716E-03 | -4.328E-04 | -1.578E-04 | 6.544E-05 | 0 | 0 | 0 |
| 8 | 0 | -7.353E-05 | 2.341E-03 | -2.067E-05 | -1.261E-05 | 0 | 0 | 0 |
| 9 | -2.719 | -1.185E-02 | 1.71E-03 | 9.533E-05 | -1.102E-05 | -3.537E-07 | 1.675E-08 | 0 |
| 10 | 0 | 1.516E-04 | -6.113E-04 | 2.562E-05 | -3.599E-06 | 1.878E-07 | 0 | 0 |
| 11 | 0 | -5.996E-03 | -1.191E-04 | 4.17E-06 | -9.897E-08 | 1.972E-08 | -7.065E-10 | 0 |
| 12 | 0 | -1.536E-02 | 5.61E-04 | 7.604E-06 | -9.052E-07 | 1.218E-08 | 2.204E-10 | -4.665E-12 |
| 13 | -4.942 | -8.186E-03 | 4.145E-04 | -1.769E-05 | 4.691E-07 | -8.036E-09 | 9.571E-11 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.765 | mm | 0.0271 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 41.2 deg | 5.992 | mm | 0.12 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
