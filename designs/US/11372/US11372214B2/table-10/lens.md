# Miniature camera lens, 6 elements, 1.845 mm, f/2.04

- lens: US11372214B2/table-10
- source: US11372214B2
- example: Table 10, TABLE-US-00010 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.845
- f_number: 2.04
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by AAC Optics Solutions Pte. Ltd. from the patent "Camera lens". It has 6
elements and 12 aspheric surfaces. The focal length is 1.845 mm at f/2.04.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 5.
- F-number 2.04 (focal length divided by entrance pupil diameter).
- Field: image heights up to 2.619.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -2.28060 | 0.576 | 1.5439 / 55.95 | element 1, asphere |
| 2 | -6.72720 | 0.622 | air | asphere |
| 3 | -4.72982 | 0.388 | 1.6150 / 25.92 | element 2, asphere |
| 4 | -2.98730 | 0.078 | air | asphere |
| 5 | infinity | -0.02 | air | stop |
| 6 | 5.20615 | 0.671 | 1.5267 / 76.90 | element 3, asphere |
| 7 | -2.15712 | 0.152 | air | asphere |
| 8 | 2.50552 | 0.24 | 1.6613 / 20.37 | element 4, asphere |
| 9 | 1.91683 | 0.215 | air | asphere |
| 10 | -3.48279 | 0.868 | 1.5439 / 55.95 | element 5, asphere |
| 11 | -0.79184 | 0.05 | air | asphere |
| 12 | 1.32596 | 0.33 | 1.6447 / 22.48 | element 6, asphere |
| 13 | 0.60481 | 0.4 | air | asphere |
| 14 | infinity | 0.21 | 1.5168 / 64.17 | filter or cover glass |
| 15 | infinity | 0.619 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -1.301 | 2.14E-01 | -1.286E-01 | 6.466E-02 | -2.243E-02 | 4.97E-03 | -6.247E-04 | 3.347E-05 |
| 2 | -16.86 | 2.415E-01 | 1.509E-01 | -8.609E-01 | 1.726E+00 | -1.805E+00 | 1.001E+00 | -2.287E-01 |
| 3 | 2.74 | -3.077E-02 | -2.751E-01 | 1.259E+00 | -3.478E+00 | 5.736E+00 | -5.086E+00 | 1.868E+00 |
| 4 | -13.89 | 8.448E-03 | -3.457E-01 | 1.477E+00 | -3.996E+00 | 7.541E+00 | -8.726E+00 | 4.64E+00 |
| 6 | 13.78 | 1.05E-01 | -4.094E-01 | 2.333E-01 | 4.543E+00 | -2.505E+01 | 5.3E+01 | -4.34E+01 |
| 7 | 0.4132 | -3.227E-01 | 4.614E-01 | -7.123E-01 | 7.565E-01 | -1.274E+00 | 1.689E+00 | -1.355E+00 |
| 8 | -6.228 | -4.867E-01 | 3.32E-01 | -7.953E-01 | 2.374E+00 | -4.076E+00 | 3.775E+00 | -1.6E+00 |
| 9 | -10.14 | -4.893E-02 | -3.098E-01 | 8.903E-01 | -1.197E+00 | 9.227E-01 | -3.86E-01 | 6.389E-02 |
| 10 | -27.93 | 8.592E-02 | -1.988E-01 | 5.746E-01 | -7.795E-01 | 5.409E-01 | -1.825E-01 | 2.205E-02 |
| 11 | -2.286 | 9.8E-03 | -8.161E-02 | -7.457E-02 | 2.495E-01 | -1.739E-01 | 5.489E-02 | -7.375E-03 |
| 12 | -16.92 | -1.458E-01 | -5.011E-02 | 6.576E-02 | -2.364E-02 | 4.937E-03 | -6.29E-04 | 3.43E-05 |
| 13 | -4.359 | -1.66E-01 | 8.773E-02 | -3.857E-02 | 1.157E-02 | -2.062E-03 | 1.777E-04 | -4.178E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.845 | mm | 0.00738 | printed | TABLE-US-00010 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- Rows without a number or with a jump in the numbers of the patent are counted here, so the surface
  numbers from there on differ from those of the patent. Patent numbers in order: 1, 2, 3, 4, none,
  5, 6, 7, 8, 9, 10, 11, 12, 13, 14.
- A14 of surface 2 is printed as -1.001E+00. With the plus sign the rays meet within 0.01 mm up to
  60 degrees, with the minus sign they miss the lens beyond 40 degrees.
