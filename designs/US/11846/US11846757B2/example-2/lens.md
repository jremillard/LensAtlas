# Miniature camera lens, 6 elements, 6.08 mm

- lens: US11846757B2/example-2
- source: US11846757B2
- example: Example 2, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.08
- f_number: not given
- half_field_deg: 24.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 6.08 mm, with a half
field of 24.1 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: surface 1.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 24.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6124 | air | 0 in the patent, stop |
| 2 | 1.5629 | 0.96 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -16.9173 | 0.05 | air | 2 in the patent, asphere |
| 4 | 12.5786 | 0.23 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.0409 | 0.2925 | air | 4 in the patent, asphere |
| 6 | 5.4369 | 0.2122 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 1.8715 | 0.3557 | air | 6 in the patent, asphere |
| 8 | 5.2972 | 0.23 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | 5.225 | 0.0736 | air | 8 in the patent, asphere |
| 10 | 8.5124 | 0.2683 | 1.65 / 23.5 | 9 in the patent, element 5, asphere |
| 11 | -3626.35 | 1.4538 | air | 10 in the patent, asphere |
| 12 | -3.5527 | 0.4408 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | 500 | 0.297 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4361 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -0.074 | 3.16E-04 | -8E-04 | -8E-04 | 1.917E-03 | -1.19E-03 | 0 | 0 |
| 3 | -55.7248 | -3.584E-02 | 1.5939E-01 | -1.7455E-01 | 8.6221E-02 | -1.633E-02 | 0 | 0 |
| 4 | -23.0595 | -6.9E-02 | 2.6589E-01 | -2.7525E-01 | 1.3444E-01 | -2.48E-02 | 0 | 0 |
| 5 | 1.9574 | -8.67E-03 | 2.1138E-01 | -2.0394E-01 | 2.2975E-01 | -1.1336E-01 | 0 | 0 |
| 6 | 5.045 | 7.324E-03 | 1.9937E-01 | -1.1949E-01 | 1.7858E-01 | -9.538E-02 | 0 | 0 |
| 7 | -3.7882 | -5.32E-03 | 1.4525E-01 | -1.82E-02 | 9.792E-03 | 8.685E-02 | 0 | 0 |
| 8 | -55.8988 | -1.5937E-01 | -3.248E-01 | 1.6759E-01 | 1.8962E-01 | -2.3655E-01 | 0 | 0 |
| 9 | -36.2019 | -1.928E-02 | -4.4455E-01 | 5.4896E-01 | -3.2035E-01 | 7.8567E-02 | 0 | 0 |
| 10 | 21.7073 | 2.4841E-02 | 6.6141E-02 | -5.453E-02 | 1.5923E-02 | -1.94E-03 | 0 | 0 |
| 11 | -99 | -3.163E-02 | 1.6581E-01 | -9.983E-02 | 2.4071E-02 | -2.28E-03 | 0 | 0 |
| 12 | -21.3043 | -2.4119E-01 | 1.8629E-01 | -1.3797E-01 | 6.4838E-02 | -1.566E-02 | 1.808E-03 | -7.7255E-05 |
| 13 | -99 | -2.1927E-01 | 1.6014E-01 | -9.912E-02 | 3.5682E-02 | -6.46E-03 | 3.76E-04 | 2.1533E-05 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.08 | mm | 0.14 | printed | lens table of Example 2 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.67 | mm | 0.0214 | printed | lens table of Example 2 in text.md |
| f_element6 | focal length of element 6 in air |  | -6.45 | mm | 0.0516 | printed | lens table of Example 2 in text.md |
| f_element2 | focal length of element 2 in air |  | -6.07 | mm | 0.0486 | printed | lens table of Example 2 in text.md |
| f_element3 | focal length of element 3 in air |  | -5.33 | mm | 0.0426 | printed | lens table of Example 2 in text.md |
| f_element4 | focal length of element 4 in air |  | 5539 | mm | 44.3 | printed | lens table of Example 2 in text.md |
| f_element5 | focal length of element 5 in air |  | 13.17 | mm | 0.105 | printed | lens table of Example 2 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.976 mm and the patent prints 6.08. The indices are printed with
  two decimals only, which explains the difference; real rays focus sharply at the printed image
  plane. The tolerance of the expected value is wide enough for this.
- The focal length of the single lens `f_element4` differs from the table by 3.5 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 2 %.
