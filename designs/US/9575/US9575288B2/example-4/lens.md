# Miniature camera lens, 5 elements, 2.92 mm, f/2.24

- lens: US9575288B2/example-4
- source: US9575288B2
- example: Example 4, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.92
- f_number: 2.24
- half_field_deg: 37.9
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
10 aspheric surfaces. The focal length is 2.92 mm at f/2.24, with a half field of 37.9 degrees.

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
- Half field: 37.9 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.15 | air | stop |
| 2 | 1.197 | 0.401 | 1.535 / 56.16 | element 1, asphere |
| 3 | -8.46 | 0.027 | air | asphere |
| 4 | 28.428 | 0.23 | 1.614 / 25.58 | element 2, asphere |
| 5 | 1.813 | 0.252 | air | asphere |
| 6 | 4.921 | 0.292 | 1.535 / 56.16 | element 3, asphere |
| 7 | 6.139 | 0.294 | air | asphere |
| 8 | -15.081 | 0.369 | 1.535 / 56.16 | element 4, asphere |
| 9 | -1.16 | 0.298 | air | asphere |
| 10 | -11.05 | 0.309 | 1.535 / 56.16 | element 5, asphere |
| 11 | 1.13 | 0.13 | air | asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 |  |
| 13 | infinity | 0.561 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.01087 | -2.336E-02 | -1.97E-01 | 5.61E-01 | -1.568E+00 | 0 | 0 | 0 |
| 3 | 0 | 1.745E-01 | -3.588E-01 | -9.834E-01 | 1.128E+00 | 0 | 0 | 0 |
| 4 | 0 | 1.776E-01 | 2.419E-01 | -2.299E+00 | 3.23E+00 | 0 | 0 | 0 |
| 5 | 4.75 | -7.572E-02 | 3.921E-01 | -7.178E-01 | 2.812E-01 | 0 | 0 | 0 |
| 6 | 0 | -3.828E-01 | 2.024E-01 | 4.072E-01 | 0 | 0 | 0 | 0 |
| 7 | 0 | -4.166E-01 | 1.897E-01 | -4.113E-01 | 8.384E-01 | -1.303E-01 | 0 | 0 |
| 8 | 0 | 1.127E-01 | -2.63E-01 | -2.28E-02 | 0 | 0 | 0 | 0 |
| 9 | -7.333 | -1.413E-03 | 3.753E-01 | -6.175E-01 | 3.697E-01 | -8.292E-02 | 0 | 0 |
| 10 | -89.29 | -3.356E-01 | 2.263E-01 | -6.704E-02 | 8.518E-03 | 0 | 0 | 0 |
| 11 | -8.539 | -2.221E-01 | 1.508E-01 | -7.817E-02 | 2.247E-02 | -3.382E-03 | 1.395E-04 | 2.177E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.92 | mm | 0.0117 | printed | TABLE-US-00007 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 0.83 | mm | 0.006 | printed | TABLE-US-00007 or the text next to it |
| ih | image height of the chief ray, magnitude | 37.9 deg | 2.3 | mm | 0.051 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and corrected: image height.
