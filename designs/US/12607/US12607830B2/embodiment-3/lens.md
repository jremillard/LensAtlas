# Camera lens, 7 elements, 2.733 mm

- lens: US12607830B2/embodiment-3
- source: US12607830B2
- example: Embodiment 3, in text.md
- type: camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.733
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Suzhou) Co., Ltd. from the patent "Camera optical lens". It has 7
elements and 10 aspheric surfaces. The focal length is 2.733 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.694 | 0.796 | 1.7 / 48.11 | element 1 |
| 2 | 1.225 | 1.006 | air |  |
| 3 | -74.076 | 0.244 | 1.661 / 20.53 | element 2, asphere |
| 4 | -7.716 | 0.281 | air | asphere |
| 5 | 3.084 | 0.344 | 1.537 / 55.98 | element 3, asphere |
| 6 | 177.131 | 0.186 | air | asphere |
| 7 | 5.046 | 0.149 | 1.661 / 20.53 | element 4, asphere |
| 8 | 2.479 | 0.03 | air | asphere |
| 9 | 3.588 | 0.547 | 1.5891 / 61.25 | element 5 |
| 10 | -2.145 | 1.09 | air |  |
| 11 | 4.202 | 0.277 | 1.661 / 20.53 | element 6, asphere |
| 12 | 2.114 | 0.387 | air | asphere |
| 13 | 2.74 | 0.973 | 1.537 / 55.98 | element 7, asphere |
| 14 | 2.494 | 0.28 | air | asphere |
| 15 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 16 | infinity | 0.203 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 3 | 4343.4 | 0.14759 | 0.15198 | -0.080154 | 0.34102 | -0.14337 | 0.11114 | 0.38021 |
| 4 | -101.07 | 0.14243 | 0.016939 | 0.016478 | 0.15301 | -0.1679 | 0.28309 | 0.05196 |
| 5 | 7.0284 | 0.039491 | -0.042163 | 0.020781 | -0.011797 | 0.0011687 | 0.01606 | -5.6514E-04 |
| 6 | 4.4951E+04 | 0.0048567 | -0.040893 | -0.0044648 | 0.035624 | -0.021445 | -7.1358E-04 | 0.034961 |
| 7 | -2.5166 | -0.09041 | -0.04744 | 0.059028 | -0.02897 | -0.0080027 | 0.029357 | 0.0063197 |
| 8 | -5.2616 | -0.066822 | -0.017534 | 0.063788 | 0.066076 | -0.18845 | 0.13548 | 0.068822 |
| 11 | -45.626 | -0.85651 | 1.8734 | -4.5129 | 4.3967 | 1.6666 | -7.4607 | -1.7394 |
| 12 | -23.993 | -1.3108 | 2.3488 | -3.9657 | 1.2434 | 6.0194 | -13.012 | 8.6436 |
| 13 | -22.974 | -3.3585 | -4.6665 | 36.821 | -79.758 | 37.956 | 39.26 | -13.882 |
| 14 | -0.7413 | -6.5421 | 8.6469 | -2.4356 | -9.2375 | 5.4834 | 6.3437 | -9.8039 |

| surface | A18 | A20 | A22 |
|---|---|---|---|
| 3 | 0.15477 | -0.18153 | -0.087273 |
| 4 | -0.28203 | 0.30262 | 0.12279 |
| 5 | -0.0071584 | 0.0095724 | -0.0021118 |
| 6 | 0.0077565 | -0.0026218 | -0.0031523 |
| 7 | -0.016645 | 0.0098943 | 6.132E-04 |
| 8 | -0.18656 | 0.11649 | -0.020511 |
| 11 | 16.663 | -15.854 | 4.5065 |
| 12 | 2.5924 | -5.9502 | 3.881 |
| 13 | -87.856 | 176.93 | -124.25 |
| 14 | 10.453 | -7.3481 | 1.4794 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.733 | mm | 0.0109 | printed | lens table of Embodiment 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
