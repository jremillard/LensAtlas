# Miniature camera lens, 9 elements, 6.7133 mm, f/1.5

- lens: US12681269B2/table-15
- source: US12681269B2
- example: Table 15, TABLE-US-00015 in text.md
- type: miniature camera lens
- elements: 9
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.7133
- f_number: 1.5
- half_field_deg: 40.567
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Samsung Electro-Mechanics Co., Ltd. from the patent "Optical imaging
system". It has 9 elements and 18 aspheric surfaces. The focal length is 6.7133 mm at f/1.5, with a
half field of 40.567 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number 1.5 (focal length divided by entrance pupil diameter).
- Half field: 40.567 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.036 | 1.166 | 1.544 / 55.99 | element 1, asphere |
| 2 | 12.673 | 0.106 | air | asphere |
| 3 | 4.076 | 0.231 | 1.671 / 19.24 | element 2, asphere |
| 4 | 2.900 | 0.508 | air | asphere |
| 5 | 7.355 | 0.391 | 1.544 / 55.99 | element 3, asphere |
| 6 | 7.878 | 0.167 | air | asphere |
| 7 | 8.461 | 0.255 | 1.544 / 55.99 | element 4, asphere |
| 8 | 23.301 | 0.504 | air | asphere |
| 9 | 159.181 | 0.341 | 1.671 / 19.24 | element 5, asphere |
| 10 | 18.200 | 0.145 | air | asphere |
| 11 | 28.525 | 0.347 | 1.544 / 55.99 | element 6, asphere |
| 12 | -49.736 | 0.419 | air | asphere |
| 13 | 6.842 | 0.388 | 1.614 / 25.94 | element 7, asphere |
| 14 | 12.179 | 0.203 | air | asphere |
| 15 | 4.671 | 0.6 | 1.567 / 37.40 | element 8, asphere |
| 16 | 4.344 | 0.653 | air | asphere |
| 17 | 2.424 | 0.456 | 1.535 / 55.74 | element 9, asphere |
| 18 | 1.591 | 0.341 | air | asphere |
| 19 | infinity | 0.21 | air |  |
| 20 | infinity | 0.79 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 | A22 | A24 | A26 | A28 | A30 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.716 | 2.158E-03 | 2.477E-03 | -2.74E-03 | -1.173E-04 | 3.018E-03 | -3.114E-03 | 1.674E-03 | -5.628E-04 | 1.251E-04 | -1.863E-05 | 1.829E-06 | -1.127E-07 | 3.909E-09 | -5.734E-11 |
| 2 | -10.996 | -1.034E-02 | -3.391E-02 | 1.362E-01 | -2.14E-01 | 2.001E-01 | -1.247E-01 | 5.424E-02 | -1.675E-02 | 3.675E-03 | -5.643E-04 | 5.844E-05 | -3.803E-06 | 1.342E-07 | -1.742E-09 |
| 3 | -11.459 | -2.534E-02 | -2.194E-02 | 1.651E-01 | -2.944E-01 | 2.962E-01 | -1.965E-01 | 9.118E-02 | -3.041E-02 | 7.355E-03 | -1.282E-03 | 1.574E-04 | -1.294E-05 | 6.4E-07 | -1.441E-08 |
| 4 | -4.098 | -2.318E-02 | 2.774E-02 | -4.134E-03 | 4.569E-03 | -4.936E-02 | 8.86E-02 | -8.299E-02 | 4.962E-02 | -2.033E-02 | 5.84E-03 | -1.165E-03 | 1.544E-04 | -1.221E-05 | 4.35E-07 |
| 5 | -23.15 | -6.813E-03 | 9.834E-03 | -4.884E-02 | 1.282E-01 | -1.921E-01 | 1.829E-01 | -1.186E-01 | 5.429E-02 | -1.783E-02 | 4.21E-03 | -7.03E-04 | 7.932E-05 | -5.442E-06 | 1.714E-07 |
| 6 | -89.523 | 1.057E-03 | -4.8E-02 | 1.832E-01 | -4.714E-01 | 8.132E-01 | -9.77E-01 | 8.379E-01 | -5.197E-01 | 2.337E-01 | -7.54E-02 | 1.701E-02 | -2.548E-03 | 2.275E-04 | -9.16E-06 |
| 7 | -72.751 | -1.29E-03 | -7.857E-03 | 1.034E-02 | -1.15E-02 | -6.977E-04 | 1.708E-02 | -2.268E-02 | 1.627E-02 | -7.39E-03 | 2.219E-03 | -4.395E-04 | 5.493E-05 | -3.875E-06 | 1.146E-07 |
| 8 | 70.531 | -1.152E-02 | 2.108E-02 | -3.651E-02 | -2.525E-02 | 2.088E-01 | -4.038E-01 | 4.404E-01 | -3.112E-01 | 1.494E-01 | -4.931E-02 | 1.104E-02 | -1.602E-03 | 1.362E-04 | -5.154E-06 |
| 9 | 0 | -1.924E-02 | -2.682E-02 | 9.098E-02 | -1.619E-01 | 1.931E-01 | -1.667E-01 | 1.078E-01 | -5.285E-02 | 1.949E-02 | -5.288E-03 | 1.017E-03 | -1.304E-04 | 9.958E-06 | -3.41E-07 |
| 10 | 0 | 9.343E-03 | -1.266E-01 | 2.859E-01 | -4.085E-01 | 3.979E-01 | -2.759E-01 | 1.396E-01 | -5.207E-02 | 1.429E-02 | -2.846E-03 | 3.985E-04 | -3.711E-05 | 2.058E-06 | -5.126E-08 |
| 11 | 72.471 | 4.349E-02 | -1.065E-01 | 1.471E-01 | -1.298E-01 | 7.215E-02 | -2.52E-02 | 5.154E-03 | -3.838E-04 | -9.352E-05 | 3.293E-05 | -4.819E-06 | 3.958E-07 | -1.778E-08 | 3.414E-10 |
| 12 | -30.426 | 2.489E-02 | -7.82E-02 | 1.158E-01 | -1.046E-01 | 6.165E-02 | -2.527E-02 | 7.505E-03 | -1.648E-03 | 2.684E-04 | -3.193E-05 | 2.683E-06 | -1.497E-07 | 4.942E-09 | -7.245E-11 |
| 13 | 0 | -3.524E-02 | 1.194E-02 | -4.777E-03 | 8.18E-03 | -7.824E-03 | 4.109E-03 | -1.391E-03 | 3.272E-04 | -5.504E-05 | 6.617E-06 | -5.546E-07 | 3.067E-08 | -1.002E-09 | 1.461E-11 |
| 14 | -10.275 | -4.586E-02 | 3.161E-02 | -2.623E-02 | 2.015E-02 | -1.055E-02 | 3.6E-03 | -8.264E-04 | 1.31E-04 | -1.452E-05 | 1.12E-06 | -5.892E-08 | 2.01E-09 | -4.006E-11 | 3.532E-13 |
| 15 | -6.621 | -6.591E-03 | 9.27E-03 | -1.334E-02 | 6.964E-03 | -2.204E-03 | 4.481E-04 | -5.766E-05 | 4.296E-06 | -1.013E-07 | -1.313E-08 | 1.531E-09 | -7.563E-11 | 1.916E-12 | -2.03E-14 |
| 16 | -99 | 6.808E-02 | -4.125E-02 | 1.517E-02 | -4.439E-03 | 1.008E-03 | -1.707E-04 | 2.1E-05 | -1.856E-06 | 1.169E-07 | -5.187E-09 | 1.583E-10 | -3.16E-12 | 3.715E-14 | -1.952E-16 |
| 17 | -25.397 | -6.437E-02 | 8.746E-03 | 1.313E-03 | -7.503E-04 | 1.538E-04 | -1.938E-05 | 1.671E-06 | -1.023E-07 | 4.493E-09 | -1.403E-10 | 3.039E-12 | -4.332E-14 | 3.651E-16 | -1.377E-18 |
| 18 | -7.357 | -4.543E-02 | 9.166E-03 | -1.173E-03 | -7.063E-06 | 3.347E-05 | -6.039E-06 | 5.623E-07 | -3.186E-08 | 1.135E-09 | -2.44E-11 | 2.602E-13 | 2.287E-16 | -3.453E-17 | 2.478E-19 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.7133 | mm | 0.0269 | printed | TABLE-US-00015 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
