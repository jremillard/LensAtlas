# Miniature camera lens, 6 elements, 3.06 mm, f/2.2

- lens: US9354427B2/example-6
- source: US9354427B2
- example: Example 6, TABLE-US-00011 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.06
- f_number: 2.2
- half_field_deg: 37
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 6 elements and
12 aspheric surfaces. The focal length is 3.06 mm at f/2.2, with a half field of 37 degrees.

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
- Half field: 37.0 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.155 | air | stop |
| 2 | 1.3625 | 0.452 | 1.544 / 55.57 | element 1, asphere |
| 3 | -14.0759 | 0.048 | air | asphere |
| 4 | 50.5761 | 0.19 | 1.635 / 23.91 | element 2, asphere |
| 5 | 2.383 | 0.232 | air | asphere |
| 6 | 3.6079 | 0.268 | 1.535 / 56.16 | element 3, asphere |
| 7 | 3.4 | 0.333 | air | asphere |
| 8 | -2.6281 | 0.488 | 1.544 / 55.57 | element 4, asphere |
| 9 | -0.6567 | 0.069 | air | asphere |
| 10 | 2.423 | 0.223 | 1.535 / 56.16 | element 5, asphere |
| 11 | 0.736 | 0.383 | air | asphere |
| 12 | -2.5616 | 0.195 | 1.535 / 56.16 | element 6, asphere |
| 13 | -80.3679 | 0.1 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.542 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 2 | 0.5529 | -4.475E-02 | 2.53E-02 | -5.731E-01 | 7.221E-01 | 9.255E-01 | -2.96E+00 |
| 3 | 0 | -3.264E-01 | 2.073E+00 | -7.936E+00 | 1.776E+01 | -2.56E+01 | 1.558E+01 |
| 4 | 0 | -5.312E-01 | 3.695E+00 | -1.211E+01 | 2.411E+01 | -3.265E+01 | 2.091E+01 |
| 5 | -26.44 | -1.288E-01 | 1.594E+00 | -3.988E+00 | 5.913E+00 | -6.945E+00 | 4.41E+00 |
| 6 | 0 | -4.876E-01 | 4.384E-01 | -4.459E-01 | 1.118E+00 | -8.321E-01 | 0 |
| 7 | 0 | -2.565E-01 | 1.183E-01 | -2.816E-01 | 4.144E-01 | 0 | 0 |
| 8 | 0 | 1.65E-01 | -6.893E-02 | -4.22E-03 | -8.912E-02 | 5.659E-02 | 0 |
| 9 | -4.677 | -2.263E-01 | 3.482E-01 | -1.691E-01 | 9.138E-02 | -6.628E-02 | 1.613E-02 |
| 10 | 0 | -3.285E-01 | 7.124E-02 | 1.991E-02 | -1.178E-02 | 3.772E-03 | -1.021E-03 |
| 11 | -8.073 | -2.039E-01 | 9.629E-02 | -4.098E-02 | 1.397E-02 | -3.311E-03 | 3.329E-04 |
| 12 | 0 | 5.874E-02 | -8.311E-03 | 1.666E-04 | 1.675E-04 | 0 | 0 |
| 13 | 0 | -3.244E-02 | 6.388E-03 | -1.115E-03 | 7.448E-05 | 0 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.06 | mm | 0.0122 | printed | TABLE-US-00011 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.78 | mm | 0.006 | printed | TABLE-US-00011 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.0 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00011 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
