# Miniature camera lens, 7 elements, 3.89 mm, f/1.57

- lens: US11650399B2/table-26
- source: US11650399B2
- example: Table 26, in text.md
- type: miniature camera lens
- elements: 7
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.89
- f_number: 1.57
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 7 elements and 14 aspheric surfaces. The patent prints no focal length; the table
gives 3.856 mm.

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
- Field: image heights up to 3.12.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5537 | air | 0 in the patent, stop |
| 2 | 1.732 | 0.68 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 28.2159 | 0.0599 | air | 2 in the patent, asphere |
| 4 | 4.9915 | 0.2008 | 1.65 / 23.5 | 3 in the patent, element 2, asphere |
| 5 | 2.2365 | 0.3532 | air | 4 in the patent, asphere |
| 6 | 17.1106 | 0.3527 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -12.6381 | 0.1869 | air | 6 in the patent, asphere |
| 8 | -5.4989 | 0.4471 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -8.3859 | 0.3426 | air | 8 in the patent, asphere |
| 10 | -5.0794 | 0.6233 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -1.5169 | 0.025 | air | 10 in the patent, asphere |
| 12 | 2.3072 | 0.3074 | 1.65 / 23.5 | 11 in the patent, element 6, asphere |
| 13 | 1.9058 | 0.5854 | air | 12 in the patent, asphere |
| 14 | -2.4187 | 0.28 | 1.55 / 56.1 | 13 in the patent, element 7, asphere |
| 15 | 5.241 | 0.1014 | air | 14 in the patent, asphere |
| 16 | infinity | 0.11 | 1.52 / 64.2 | 15 in the patent |
| 17 | infinity | 0.4042 | air | 16 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.1442 | 0.001384 | 0.011655 | -0.02636 | 0.043515 | -0.03805 | 0.018005 | -0.00365 |  |  |
| 3 | 99 | -0.05026 | 0.21747 | -0.40475 | 0.4706 | -0.33896 | 0.13681 | -0.02354 |  |  |
| 4 | 5.9161 | -0.17586 | 0.41278 | -0.70349 | 0.83569 | -0.63817 | 0.28422 | -0.05544 |  |  |
| 5 | 1.1557 | -0.1465 | 0.2183 | -0.18432 | -0.09788 | 0.50701 | -0.52052 | 0.20102 |  |  |
| 6 | -16.8624 | -0.078374 | 0.015079 | -0.04926 | -0.30355 | 1.6618 | -3.6514 | 4.2834 | -2.6069 | 0.65226 |
| 7 | -69.8681 | -0.086009 | -0.15797 | 0.60777 | -2.1024 | 4.6414 | -6.4016 | 5.4247 | -2.5835 | 0.52674 |
| 8 | 22.5229 | -0.089624 | -0.078173 | 0.084972 | -0.37329 | 1.1557 | -2.0533 | 2.2222 | -1.3383 | 0.33976 |
| 9 | 30.3891 | -0.034364 | -0.069564 | 0.11048 | -0.25724 | 0.41301 | -0.39664 | 0.22911 | -0.07504 | 0.010893 |
| 10 | -43.4151 | 0.026075 | -0.053063 | 0.022603 | -0.01113 | -0.01813 | 0.032003 | -0.01839 | 0.004535 | -0.0004 |
| 11 | -1.0145 | 0.051063 | -0.026325 | -0.01347 | 0.057869 | -0.08158 | 0.058737 | -0.02244 | 0.004358 | -0.00034 |
| 12 | -11.4542 | -0.04409 | -0.044537 | 0.049937 | -0.04636 | 0.026107 | -0.00845 | 0.001595 | -0.00016 | 7.05e-06 |
| 13 | -7.4272 | -0.068473 | 0.011526 | -0.00798 | 0.002692 | 0.000132 | -0.00024 | 4.89e-05 | -3.6e-06 | 6.17e-08 |
| 14 | -3.2277 | -0.063481 | 0.030023 | 0.004717 | -0.0063 | 0.001982 | -0.00032 | 2.86e-05 | -1.3e-06 | 1.75e-08 |
| 15 | -35.5615 | -0.064758 | 0.035992 | -0.01533 | 0.0055 | -0.00149 | 0.000269 | -3e-05 | 1.87e-06 | -5e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.89 | mm | 0.039 | printed | last thickness of the lens table in text.md |
| bf | paraxial focus from the last surface of the table |  | 0.4042 | mm | 0.077 | printed | last thickness of the lens table in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because real rays focus
  sharply at the image plane that the printed distances give.
- Focal length: the table gives 3.856 mm and the patent prints 3.89. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
