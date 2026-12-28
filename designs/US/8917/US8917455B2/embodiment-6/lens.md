# Miniature camera lens, 7 elements, 4.521 mm, f/3.76

- lens: US8917455B2/embodiment-6
- source: US8917455B2
- example: Numerical Embodiment 6, TABLE-US-00006 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere, conic
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.521
- f_number: 3.76
- half_field_deg: 35.28
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Olympus Corporation from the patent "Variable power optical system and
image pickup apparatus having the same". It has 7 elements and 10 aspheric surfaces. The focal
length is 4.521 mm at f/3.76, with a half field of 35.28 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 6.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 35.2835 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -20.7452 | 0.4261 | 1.76802 / 49.24 | element 1, asphere |
| 2 | 3.1798 | 0.5199 | 1.63387 / 23.38 | element 2, conic |
| 3 | 11.5413 | 4.604 | air | asphere |
| 4 | 2.5653 | 0.7836 | 1.6935 / 53.21 | element 3, asphere |
| 5 | -9.5581 | 0.1627 | air | asphere |
| 6 | infinity | 0.1056 | air | stop |
| 7 | 6.3829 | 0.6523 | 1.77377 / 47.17 | element 4, asphere |
| 8 | -16.9084 | 0.3267 | 1.84666 / 23.78 | element 5 |
| 9 | 2.6017 | 0.557 | air | asphere |
| 10 | -1663.5639 | 0.3688 | 1.58913 / 61.14 | element 6, asphere |
| 11 | 9.0733 | 1.247 | air | asphere |
| 12 | -6.3464 | 0.7403 | 1.82114 / 24.06 | element 7, asphere |
| 13 | -4.0025 | 2.2296 | air | asphere |
| 14 | infinity | 0.3796 | 1.51633 / 64.14 |  |
| 15 | infinity | 0.4 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 |
|---|---|---|---|---|---|
| 1 | -375.93 | -1.1548E-02 | 2.04009E-03 | -2.03463E-04 | 9.13064E-06 |
| 2 | -4.767 | 0 | 0 | 0 | 0 |
| 3 | 19.716 | -8.39462E-03 | 8.7409E-04 | -3.16644E-05 | -9.08607E-06 |
| 4 | -5.335 | 3.95944E-02 | -2.26682E-04 | 1.21738E-03 | -2.20735E-05 |
| 5 | -1.433 | 5.93078E-02 | -5.72481E-03 | -1.00605E-05 | -4.2342E-04 |
| 7 | 0.827 | 7.27634E-02 | -2.04547E-02 | 2.74787E-03 | -2.76359E-03 |
| 9 | 3.493 | 2.51814E-02 | -9.44244E-04 | -9.17287E-03 | -9.81182E-03 |
| 10 | 0 | 2.01378E-02 | 2.42834E-03 | -6.6111E-04 | -3.37042E-05 |
| 11 | 1.229 | 2.32836E-02 | 1.19434E-03 | -5.32506E-05 | -1.30308E-04 |
| 12 | -0.983 | 3.30959E-03 | 1.23354E-04 | 0 | 0 |
| 13 | -1.651 | -8.10707E-05 | -7.42911E-05 | 1.46926E-05 | 0 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.521 | mm | 0.0181 | printed | TABLE-US-00006 or the text next to it |
| bf | paraxial focus from the last surface with power, plane plates counted as thickness / index |  | 2.88 | mm | 0.0115 | printed | TABLE-US-00006 or the text next to it |
| ih | image height of the chief ray, magnitude | 35.2835 deg | 2.9 | mm | 0.058 | printed | TABLE-US-00006 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. A lens was only taken if the printed focal
  length follows from the table at every position, at least one other printed number agrees, and
  real rays focus at the image plane.
- A second AI compared the numbers with the text of the patent and found no mistake.
