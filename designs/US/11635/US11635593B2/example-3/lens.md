# Wide-angle lens, 6 elements, 1.56 mm, f/2.24

- lens: US11635593B2/example-3
- source: US11635593B2
- example: Example 3, in text.md
- type: wide-angle lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 1.56
- f_number: 2.24
- half_field_deg: 60.42
- wavelength_um: 0.5876
- reading: program

## Description

A wide-angle lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging system".
It has 6 elements and 12 aspheric surfaces. The focal length is 1.56 mm at f/2.24, with a half field
of 60.42 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.0815 behind surface 4, the middle of the space.
- Entrance pupil diameter: focal length divided by F-number.
- Half field: 60.42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | -26.682 | 0.277 | 1.544 / 56.11 | element 1, asphere |
| 2 | 1.615 | 0.435 | air | asphere |
| 3 | 1.281 | 0.28 | 1.661 / 20.35 | element 2, asphere |
| 4 | 1.435 | 0.163 | air | asphere |
| 5 | 2.412 | 0.495 | 1.544 / 56.11 | element 3, asphere |
| 6 | -1.531 | 0.166 | air | asphere |
| 7 | 11.407 | 0.261 | 1.661 / 20.35 | element 4, asphere |
| 8 | 2.481 | 0.102 | air | asphere |
| 9 | -10.142 | 0.79 | 1.544 / 56.11 | element 5, asphere |
| 10 | -0.658 | 0.059 | air | asphere |
| 11 | 1.82 | 0.426 | 1.639 / 23.52 | element 6, asphere |
| 12 | 0.619 | 0.321 | air | asphere |
| 13 | infinity | 0.11 | 1.517 / 64.2 |  |
| 14 | infinity | 0.489 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 3.13478E-01 | -3.01613E-01 | 2.83915E-01 | -1.82117E-01 | 6.98015E-02 | -1.26722E-02 | 0 |
| 2 | 0 | 3.78699E-01 | -5.94951E-02 | -2.2136E-02 | 3.44698E-01 | -2.2454E-02 | -2.48612E-01 | 0 |
| 3 | 0 | -1.67141E-01 | 1.31118E-01 | -9.82811E-01 | 2.4122E+00 | -1.53882E+00 | 0 | 0 |
| 4 | 0 | -5.16722E-03 | 7.45692E-02 | 1.90457E+00 | -7.84376E+00 | 2.73879E+01 | 0 | 0 |
| 5 | -3.631 | -4.86048E-03 | 3.28893E-01 | -6.11308E+00 | 3.78288E+01 | -1.14178E+02 | 1.18489E+02 | 0 |
| 6 | 3.826 | -2.94701E-01 | 8.1526E-01 | -4.0518E+00 | 1.07136E+01 | -1.55294E+01 | 7.74111E+00 | 0 |
| 7 | 0 | -7.96991E-01 | 1.20696E+00 | -3.90947E+00 | 7.59195E+00 | -1.07881E+01 | 5.91625E+00 | 0 |
| 8 | -28.99 | -2.55058E-01 | 2.20961E-01 | 1.69739E-01 | -7.07158E-01 | 5.7898E-01 | -1.44867E-01 | 0 |
| 9 | 99 | 1.28419E-01 | -6.05444E-01 | 1.78292E+00 | -2.4909E+00 | 1.7499E+00 | -4.83609E-01 | 0 |
| 10 | -0.7392 | 8.29392E-01 | -1.94199E+00 | 4.01154E+00 | -5.1301E+00 | 3.62857E+00 | -1.00064E+00 | 0 |
| 11 | 0 | -4.03896E-01 | 7.32711E-02 | 2.51389E-01 | -4.13592E-01 | 2.29599E-01 | -4.29139E-02 | 2.24207E-04 |
| 12 | -4.516 | -2.32641E-01 | 2.00682E-01 | -1.32084E-01 | 5.23083E-02 | -1.22355E-02 | 1.52811E-03 | -7.66512E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 1.56 | mm | 0.00624 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Stop: the patent says only that it is between the second and the third lens.
