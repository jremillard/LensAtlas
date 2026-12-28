# Miniature camera lens, 7 elements, 7.04 mm, f/1.73

- lens: US10191248B2/example-3
- source: US10191248B2
- example: Example 3, TABLE-US-00003 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 7.04
- f_number: 1.73
- half_field_deg: 35.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 7 elements and
14 aspheric surfaces. The focal length is 7.04 mm at f/1.73, with a half field of 35.5 degrees.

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
- Half field: 35.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.771 | air | stop |
| 2 | 3.054 | 1.031 | 1.5438 / 55.57 | element 1, asphere |
| 3 | 100 | 0.03 | air | asphere |
| 4 | 3.512 | 0.3 | 1.6349 / 23.97 | element 2, asphere |
| 5 | 2.224 | 0.893 | air | asphere |
| 6 | -100 | 0.584 | 1.5348 / 55.66 | element 3, asphere |
| 7 | -8.285 | 0.093 | air | asphere |
| 8 | -100 | 0.649 | 1.5348 / 55.66 | element 4, asphere |
| 9 | 100 | 0.832 | air | asphere |
| 10 | -8.231 | 0.611 | 1.5438 / 55.57 | element 5, asphere |
| 11 | -2.927 | 0.033 | air | asphere |
| 12 | -17.671 | 1.206 | 1.6142 / 25.58 | element 6, asphere |
| 13 | -100 | 0.454 | air | asphere |
| 14 | 100 | 0.728 | 1.5348 / 55.66 | element 7, asphere |
| 15 | 2.976 | 0.34 | air | asphere |
| 16 | infinity | 0.21 | 1.5168 / 64.2 |  |
| 17 | infinity | 0.763 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 2.495E-03 | -4.97E-04 | 1.32E-04 | -2.029E-06 | 0 | 0 | 0 |
| 3 | 0 | 1.139E-03 | 1.167E-03 | -2.268E-04 | 9.859E-06 | 0 | 0 | 0 |
| 4 | 0 | -4.195E-02 | 1.265E-02 | -2.26E-03 | 1.55E-04 | 0 | 0 | 0 |
| 5 | 0 | -4.764E-02 | 1.29E-02 | -2.37E-03 | 1.394E-04 | 8.605E-06 | 0 | 0 |
| 6 | 0 | -2.266E-03 | -2.394E-03 | 1.543E-04 | -7.792E-06 | 0 | 0 | 0 |
| 7 | 0 | -1.21E-02 | -1.613E-04 | -1.069E-04 | 6.624E-05 | 0 | 0 | 0 |
| 8 | 0 | -2.148E-02 | 9.998E-04 | 2.304E-04 | 0 | 0 | 0 | 0 |
| 9 | 0 | -1.522E-02 | -3.727E-04 | -8.733E-05 | 0 | 0 | 0 | 0 |
| 10 | 0 | -6.239E-03 | 3.258E-03 | -9.653E-04 | 6.283E-05 | 0 | 0 | 0 |
| 11 | -1.967 | 4.188E-03 | 1.782E-03 | -5.684E-04 | 4.266E-05 | 0 | 0 | 0 |
| 12 | 0 | 3.461E-03 | 7.29E-05 | -1.059E-03 | 3.034E-04 | -4.064E-05 | 2.044E-06 | 0 |
| 13 | 0 | 6.455E-03 | -4.205E-03 | 8.86E-04 | -1.14E-04 | 8.812E-06 | -3.821E-07 | 7.291E-09 |
| 14 | 0 | -2.567E-02 | 9.424E-04 | 3.86E-04 | -5.207E-05 | 2.691E-06 | -5.753E-08 | 3.131E-10 |
| 15 | -6.154 | -1.942E-02 | 2.521E-03 | -2.351E-04 | 1.41E-05 | -4.65E-07 | 6.292E-09 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 7.04 | mm | 0.0282 | printed | TABLE-US-00003 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.5 deg | 5.06 | mm | 0.101 | printed | TABLE-US-00003 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
