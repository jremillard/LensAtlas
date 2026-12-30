# Miniature camera lens, 6 elements, 6 mm

- lens: US11644649B2/table-2
- source: US11644649B2
- example: Table 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6
- f_number: not given
- half_field_deg: 23.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6 mm, with a half field
of 23.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.2789 behind surface 4, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 23.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.6786 | 0.8353 | 1.55 / 56.1 | element 1, asphere |
| 2 | 95.3012 | 0.03 | air | asphere |
| 3 | 6.3737 | 0.21 | 1.67 / 20.4 | element 2, asphere |
| 4 | 2.1842 | 0.3089 | air | asphere |
| 5 | 2.1435 | 0.21 | 1.55 / 56.1 | element 3, asphere |
| 6 | 2.0879 | 0.4695 | air | asphere |
| 7 | -7.4622 | 0.3225 | 1.65 / 23.5 | element 4, asphere |
| 8 | -3.7281 | 0.969 | air | asphere |
| 9 | -2.4937 | 0.21 | 1.55 / 56.1 | element 5, asphere |
| 10 | -4.8812 | 0.8728 | air | asphere |
| 11 | -2.7998 | 0.2878 | 1.55 / 56.1 | element 6, asphere |
| 12 | -8.6801 | 0.287 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 |  |
| 14 | infinity | 0.2872 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | 0.0634 | -0.0042582 | 0.0016825 | -0.0080995 | 0.016796 | -0.018409 | 0.0086347 | -0.0015101 |
| 2 | 99 | -0.03617 | 0.17683 | -0.37406 | 0.4239 | -0.25831 | 0.08011 | -0.0099525 |
| 3 | 7.9293 | -0.060464 | 0.1682 | -0.33883 | 0.39113 | -0.19181 | 0.016188 | 0.0088062 |
| 4 | 0.5036 | -0.021117 | 0.0058446 | 0.032881 | 0.070466 | -0.050782 | 0.08668 | -0.084582 |
| 5 | -0.3843 | -0.030383 | -0.10942 | 0.33132 | -0.32102 | 0.51192 | -0.42698 | 0.10402 |
| 6 | 0.2045 | -0.033342 | -0.094929 | 0.19978 | 0.19881 | -0.63976 | 0.90328 | -0.46928 |
| 7 | -33.2814 | -0.020375 | 0.0085357 | -0.21299 | 0.55531 | -0.72471 | 0.50316 | -0.13675 |
| 8 | 1.6424 | -9.0181e-05 | -0.025674 | -0.024324 | 0.010278 | 0.065402 | -0.099224 | 0.044117 |
| 9 | 3.0181 | 0.025048 | -0.14811 | 0.049647 | 0.051803 | -0.083869 | 0.032472 | 0.0040855 |
| 10 | 3.9027 | 0.055949 | -0.15161 | 0.11723 | -0.053687 | 0.010791 | 0.0028484 | -0.0011526 |
| 11 | -0.3171 | 0.0025343 | -0.0087484 | 0.012141 | -0.0065424 | 0.002056 | -0.00033183 | 2.1208e-05 |
| 12 | 0.7174 | -0.056017 | 0.010688 | -0.0010734 | 0.00025977 | -8.9456e-05 | 5.0073e-06 | 1.4183e-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6 | mm | 0.5 | printed | lens table of Table 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 5.891 mm and the patent prints 6.00. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
