# Camera lens, 10 elements, 18.014 mm, f/2.89

- lens: US11513316B2/example-2
- source: US11513316B2
- example: Numerical Example 2, TABLE-US-00005 in text.md
- type: camera lens
- elements: 10
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 18.014
- f_number: 2.89
- half_field_deg: 19.29
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by PANASONIC INTELLECTUAL PROPERTY MANAGEMENT CO., LTD. from the patent "Single focus
image pickup optical system, and image pickup device and camera system using single focus image
pickup optical system". It has 10 elements and 3 aspheric surfaces. The focal length is 18.014 mm at
f/2.89, with a half field of 19.29 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 19.2923 degrees.
- Image plane: the patent does not print its distance. The last thickness is the paraxial focus.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 12.3246 | 1.5612 | 2.001 / 29.1 | element 1 |
| 2 | 18.8053 | 0.2 | air |  |
| 3 | 11.3735 | 0.6 | 1.51823 / 59 | element 2 |
| 4 | 6.2902 | 3.6617 | air |  |
| 5 | infinity | 2.1921 | air | stop |
| 6 | -30.5033 | 1.9102 | 1.7725 / 49.5 | element 3, asphere |
| 7 | -5.3636 | 0.01 | 1.56732 / 42.8 | element 4 |
| 8 | -5.3636 | 0.6 | 1.75211 / 25 | element 5 |
| 9 | -14.7867 | 1.0293 | air |  |
| 10 | -7.2121 | 0.75 | 1.69895 / 30 | element 6 |
| 11 | 142.5787 | 0.01 | 1.56732 / 42.8 | element 7 |
| 12 | 142.5787 | 2.793 | 2.001 / 29.1 | element 8 |
| 13 | -12.5591 | 2.2115 | air |  |
| 14 | -56.1954 | 3.3711 | 1.7725 / 49.5 | element 9, asphere |
| 15 | -12.6565 | 1.3 | air | asphere |
| 16 | -58.9719 | 0.7 | 1.80809 / 22.8 | element 10 |
| 17 | infinity | 15.102802 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 6 | 0 | 5.34374E-05 | -9.46644E-06 | 3.37504E-06 | -5.37095E-07 | 4.39385E-08 | -1.44592E-09 |
| 14 | 0 | 1.96784E-06 | -3.08457E-07 | 1.45813E-08 | -1.91592E-10 | 0 | 0 |
| 15 | -0.998321 | 2.46609E-05 | -5.39172E-07 | 2.0028E-08 | -2.81286E-10 | 2.19599E-12 | -1.52395E-14 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 18.014 | mm | 0.0721 | printed | TABLE-US-00005 or the text next to it |
| bf | paraxial focus from the last surface of the table |  | 15.10256 | mm | 0.0604 | printed | TABLE-US-00005 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
