# Miniature camera lens, 6 elements, 5.99 mm

- lens: US11709349B2/example-5
- source: US11709349B2
- example: Example 5, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 5.99
- f_number: not given
- half_field_deg: 24
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 5.99 mm, with a half
field of 24 degrees.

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
- Half field: 24 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5524 | air | 0 in the patent, stop |
| 2 | 1.6028 | 0.8726 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | -7.0738 | 0.0747 | air | 2 in the patent, asphere |
| 4 | -1233.07 | 0.2365 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 3.546 | 0.4578 | air | 4 in the patent, asphere |
| 6 | 40.0919 | 0.2204 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 5.0276 | 0.5367 | air | 6 in the patent, asphere |
| 8 | -10.5862 | 0.3785 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | -3.9214 | 0.0862 | air | 8 in the patent, asphere |
| 10 | -2.2872 | 0.2125 | 1.55 / 56.1 | 9 in the patent, element 5, asphere |
| 11 | -9.9072 | 0.9107 | air | 10 in the patent, asphere |
| 12 | -4.941 | 0.6662 | 1.55 / 56.1 | 11 in the patent, element 6, asphere |
| 13 | -13.0148 | 0.2521 | air | 12 in the patent, asphere |
| 14 | infinity | 0.11 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.3951 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0665 | -0.00779 | -0.00922 | 0.027569 | -0.09255 | 0.16847 | -0.1861 | 0.12211 | -0.0441 | 0.006803 |
| 3 | -0.5679 | 0.037613 | -0.01436 | 0.029491 | -0.08099 | 0.13471 | -0.14459 | 0.10114 | -0.01139 | 0.007554 |
| 4 | -99 | 0.036654 | 0.032157 | -0.01324 | -0.0263 | 0.006058 | 0.048199 | -0.05758 | 0.025704 | -0.00388 |
| 5 | 5.9695 | 0.018967 | 0.083387 | -0.11918 | 0.46046 | -1.2867 | 2.0701 | -1.9084 | 0.91887 | -0.17786 |
| 6 | -99 | 0.059561 | 0.078644 | 0.43328 | -2.3422 | 6.8071 | -11.902 | 12.558 | -7.3445 | 1.8419 |
| 7 | -7.4593 | -0.002 | 0.15041 | -0.44877 | 1.9505 | -6.0121 | 11.77 | -13.872 | 9.0426 | -2.4903 |
| 8 | -3.1541 | -0.19994 | -0.26881 | 1.1538 | -5.6951 | 16.105 | -28.49 | 30.071 | -17.769 | 4.6399 |
| 9 | 9.0783 | -0.12711 | -0.2453 | 0.81901 | -2.1894 | 5.1341 | -8.7158 | 8.8454 | -4.7476 | 1.0457 |
| 10 | 3.177 | 0.03257 | -0.19713 | 0.64248 | -0.73839 | 0.73161 | -1.6678 | 2.4144 | -1.555 | 0.36669 |
| 11 | 9.0005 | 0.048358 | -0.05442 | 0.21369 | -0.4118 | 0.40612 | -0.23129 | 0.077085 | -0.01398 | 0.001065 |
| 12 | -30.6385 | -0.0683 | 0.024627 | -0.00163 | -0.00131 | 0.00086 | -0.00032 | 6.6e-05 | -7e-06 | 3.02e-07 |
| 13 | 20.0714 | -0.06322 | 0.006718 | 0.000708 | -0.00017 | -0.00055 | 0.000354 | -0.0001 | 1.41e-05 | -7.9e-07 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 5.99 | mm | 0.1 | printed | lens table of Example 5 in text.md |
| f_element1 | focal length of element 1 in air |  | 2.48 | mm | 0.0198 | printed | lens table of Example 5 in text.md |
| f_element6 | focal length of element 6 in air |  | -15.01 | mm | 0.12 | printed | lens table of Example 5 in text.md |
| f_element2 | focal length of element 2 in air |  | -5.3 | mm | 0.051 | printed | lens table of Example 5 in text.md |
| f_element3 | focal length of element 3 in air |  | -10.54 | mm | 0.0843 | printed | lens table of Example 5 in text.md |
| f_element4 | focal length of element 4 in air |  | 9.45 | mm | 0.0756 | printed | lens table of Example 5 in text.md |
| f_element5 | focal length of element 5 in air |  | -5.5 | mm | 0.051 | printed | lens table of Example 5 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- Focal length: the table gives 5.899 mm and the patent prints 5.99. The indices are printed with
  two decimals only, which explains the difference: with indices inside this rounding, the same for
  all lenses of this maker in the collection part, every printed focal length follows within about
  0.2 %.
- The focal length of the single lens `f_element4` differs from the table by 0.8 %, because the
  indices are printed with two decimals only. With indices inside this rounding, the same for all
  lenses of this maker, it follows within 0.5 %.
