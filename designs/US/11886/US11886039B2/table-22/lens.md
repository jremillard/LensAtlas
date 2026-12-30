# Miniature camera lens, 6 elements, 3.5 mm

- lens: US11886039B2/table-22
- source: US11886039B2
- example: Table 22, TABLE-US-00022 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.5
- half_field_deg: 42
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.5 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2889 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.3129 | 0.4943 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.7619 | 0.0479 | air | asphere |
| 3 | 5.1694 | 0.21 | 1.68 / 19.2 | element 2, asphere |
| 4 | 2.7513 | 0.2232 | air | asphere |
| 5 | 33.3333 | 0.2608 | 1.55 / 56.1 | element 3, asphere |
| 6 | 112.4315 | 0.112 | air | asphere |
| 7 | 7.1429 | 0.2268 | 1.68 / 19.2 | element 4, asphere |
| 8 | 6.8317 | 0.4477 | air | asphere |
| 9 | 6.1211 | 0.4211 | 1.55 / 56.1 | element 5, asphere |
| 10 | -3.2655 | 0.6079 | air | asphere |
| 11 | -4.0633 | 0.315 | 1.55 / 56.1 | element 6, asphere |
| 12 | 1.8642 | 0.3454 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.1776 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.3658 | 7.829E-03 | 8.4816E-02 | -9.269E-02 | -1.4469E+00 | 8.0323E+00 | -1.9227E+01 | 2.3898E+01 | -1.4924E+01 | 3.5826E+00 |
| 2 | 3.0431 | -1.6533E-01 | -4.507E-01 | 7.5843E+00 | -4.5653E+01 | 1.6577E+02 | -3.7818E+02 | 5.2484E+02 | -4.0292E+02 | 1.3062E+02 |
| 3 | 0 | -1.7915E-01 | -4.5229E-01 | 9.3457E+00 | -5.5659E+01 | 1.9893E+02 | -4.4864E+02 | 6.1946E+02 | -4.7475E+02 | 1.5369E+02 |
| 4 | -6.7712 | -7.939E-02 | 1.6338E+00 | -1.6935E+01 | 1.2283E+02 | -5.4786E+02 | 1.5035E+03 | -2.4801E+03 | 2.2582E+03 | -8.7119E+02 |
| 5 | 99 | -1.3998E-01 | 1.078E+00 | -1.1103E+01 | 7.0447E+01 | -2.9378E+02 | 7.7873E+02 | -1.2597E+03 | 1.1271E+03 | -4.2328E+02 |
| 6 | -99 | -2.6778E-01 | 9.0207E-01 | -4.4571E+00 | 1.9474E+01 | -6.7103E+01 | 1.5187E+02 | -2.0988E+02 | 1.5974E+02 | -5.0485E+01 |
| 7 | 0 | -5.6833E-01 | 1.2719E+00 | -3.9955E+00 | 1.1918E+01 | -2.9046E+01 | 5.0653E+01 | -5.7956E+01 | 3.8975E+01 | -1.158E+01 |
| 8 | 0 | -4.627E-01 | 9.5439E-01 | -2.9009E+00 | 7.4222E+00 | -1.315E+01 | 1.5149E+01 | -1.0472E+01 | 3.8832E+00 | -5.9039E-01 |
| 9 | 13.9425 | -2.629E-02 | -3.6431E-01 | 1.1815E+00 | -2.1546E+00 | 2.3128E+00 | -1.5725E+00 | 6.6222E-01 | -1.5496E-01 | 1.5219E-02 |
| 10 | -16.2257 | 2.1789E-02 | -2.9603E-01 | 8.1718E-01 | -1.0528E+00 | 7.4205E-01 | -3.0692E-01 | 7.4532E-02 | -9.85E-03 | 5.47E-04 |
| 11 | 0.2314 | -5.1436E-01 | 5.3326E-01 | -2.7623E-01 | 9.0082E-02 | -1.974E-02 | 2.951E-03 | -2.9E-04 | 1.75E-05 | -4.8E-07 |
| 12 | -17.704 | -2.7378E-01 | 2.5383E-01 | -1.4913E-01 | 5.6712E-02 | -1.398E-02 | 2.175E-03 | -2E-04 | 1.03E-05 | -2.2E-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.5 | mm | 0.0591 | printed | TABLE-US-00022 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.678 for 1.68 / 19.2 the focal length is 3.498 mm and the rays meet; with the printed ones it is
  3.448 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
