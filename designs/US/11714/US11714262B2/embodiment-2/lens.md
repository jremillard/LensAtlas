# Camera lens, 5 elements, 3.304 mm

- lens: US11714262B2/embodiment-2
- source: US11714262B2
- example: Embodiment 2, in text.md
- type: camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.304
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by AAC Optics (Changzhou) Co., Ltd. from the patent "Camera optical lens". It has 5
elements and 10 aspheric surfaces. The focal length is 3.304 mm.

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
| 1 | 1.947 | 1.227 | 1.5444 / 55.82 | element 1, asphere |
| 2 | -7.696 | 0.05 | air | asphere |
| 3 | -11.629 | 0.22 | 1.67 / 19.39 | element 2, asphere |
| 4 | 13.942 | 0.205 | air | asphere |
| 5 | -128.493 | 0.24 | 1.64 / 23.54 | element 3, asphere |
| 6 | 5.576 | 0.275 | air | asphere |
| 7 | 2.855 | 0.636 | 1.5444 / 55.82 | element 4, asphere |
| 8 | -2.852 | 0.136 | air | asphere |
| 9 | 1.117 | 0.333 | 1.5346 / 55.69 | element 5, asphere |
| 10 | 0.558 | 0.283 | air | asphere |
| 11 | infinity | 0.21 | 1.5168 / 64.17 |  |
| 12 | infinity | 0.555 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -0.15465 | 0.2075 | 0.30076 | -8.0666 | 62.86 | -288.47 | 824.73 | -1439.6 |
| 2 | 77.588 | 0.28187 | -4.2428 | 18.379 | -48.956 | 93.188 | -126.02 | 114.85 |
| 3 | 170.66 | 0.55486 | -5.014 | 16.74 | -30.114 | 28.534 | -0.97304 | -30.909 |
| 4 | 99 | 0.477 | -1.8596 | 2.0866 | 4.565 | -27.343 | 53.926 | -56.915 |
| 5 | 250 | -0.10645 | 0.31797 | -1.1896 | 3.2782 | -7.0038 | 11.256 | -12.836 |
| 6 | -19.469 | -0.43126 | 0.80034 | -2.2302 | 5.7693 | -10.921 | 13.765 | -10.883 |
| 7 | -11.261 | 0.13236 | -0.6874 | 1.5876 | -2.3267 | 2.0228 | -0.93553 | 0.12039 |
| 8 | 0.32462 | 0.12892 | -0.057513 | 0.010135 | 0.075545 | -0.11481 | 0.070512 | -0.021883 |
| 9 | -12.059 | -0.74147 | 0.77493 | -0.53172 | 0.28768 | -0.11716 | 0.032756 | -0.0057966 |
| 10 | -4.2331 | -0.36897 | 0.41509 | -0.32716 | 0.18178 | -0.070325 | 0.018142 | -0.0029275 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 1404.1 | -586.76 |
| 2 | -64.631 | 17.585 |
| 3 | 31.643 | -10.432 |
| 4 | 31.914 | -7.519 |
| 5 | 8.6654 | -2.4672 |
| 6 | 4.7859 | -0.85883 |
| 7 | 0.058276 | -0.016427 |
| 8 | 0.00342 | -2.1509E-04 |
| 9 | 5.8115E-04 | -2.5129E-05 |
| 10 | 2.69452E-04 | -1.0149E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.304 | mm | 0.0132 | printed | lens table of Embodiment 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
