# Camera lens, 6 elements, 4.65 mm, f/1.84

- lens: US11635588B2/table-5
- source: US11635588B2
- example: Table 5, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.65
- f_number: 1.84
- half_field_deg: 39.8
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 4.65 mm at f/1.84, with a half field
of 39.8 degrees.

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
- Half field: 39.8 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5842 | air | 0 in the patent, stop |
| 2 | 1.6003 | 0.8244 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1734 | 0.126 | air | 2 in the patent, asphere |
| 4 | 21.6322 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.0057 | 0.2268 | air | 4 in the patent, asphere |
| 6 | 8.8343 | 0.2864 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 8.5941 | 0.1873 | air | 6 in the patent, asphere |
| 8 | 20.2799 | 0.2929 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.5567 | air | 8 in the patent, asphere |
| 10 | 21.9294 | 0.6832 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 41.4545 | 0.123 | air | 10 in the patent, asphere |
| 12 | 3.4267 | 0.6888 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8221 | 0.4263 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.421 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0027 | -0.0011719 | 0.011665 | -0.036435 | 0.068719 | -0.073038 | 0.040152 | -0.0081965 | -0.0014001 | 0.00043007 |
| 3 | 0 | -0.035348 | 0.0082635 | -0.074041 | 0.25126 | -0.49108 | 0.5865 | -0.42283 | 0.1682 | -0.028296 |
| 4 | 99 | -0.052828 | 0.075454 | -0.23794 | 0.84626 | -1.7519 | 2.2052 | -1.6653 | 0.69527 | -0.1229 |
| 5 | 5.5504 | -0.012961 | 0.046725 | 0.097096 | -0.60115 | 2.0126 | -3.8036 | 4.1709 | -2.477 | 0.62695 |
| 6 | -1.3607 | -0.042843 | -0.080115 | 0.39833 | -1.683 | 4.146 | -6.4022 | 6.0384 | -3.1834 | 0.72269 |
| 7 | -45.9001 | -0.037852 | -0.1007 | 0.45628 | -1.3805 | 2.4612 | -2.8026 | 1.9726 | -0.77903 | 0.13344 |
| 8 | 99 | -0.090837 | -0.10491 | 0.33548 | -0.50114 | 0.36536 | -0.013858 | -0.2042 | 0.15076 | -0.036033 |
| 9 | 99 | -0.065753 | -0.10927 | 0.25063 | -0.28639 | 0.20554 | -0.079554 | 0.010681 | 0.0018548 | -0.00052506 |
| 10 | 45.752 | 0.0571 | -0.13119 | 0.07888 | -0.013363 | -0.024156 | 0.023149 | -0.0093448 | 0.0018354 | -0.00014228 |
| 11 | 99 | 0.10596 | -0.14137 | 0.092608 | -0.042747 | 0.013658 | -0.0028841 | 0.00037993 | -2.8167e-05 | 8.9675e-07 |
| 12 | -0.66 | -0.11883 | 0.010795 | 0.0068045 | -0.0029002 | 0.00062685 | -8.6768e-05 | 7.5497e-06 | -3.7043e-07 | 7.7448e-09 |
| 13 | -0.9817 | -0.1844 | 0.091226 | -0.042533 | 0.013972 | -0.0029862 | 0.00040436 | -3.3369e-05 | 1.5307e-06 | -2.9943e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.65 | mm | 0.0186 | printed | lens table of Table 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
