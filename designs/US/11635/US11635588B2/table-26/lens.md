# Miniature camera lens, 6 elements, 4.9 mm, f/1.91

- lens: US11635588B2/table-26
- source: US11635588B2
- example: Table 26, in text.md
- type: miniature camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.9
- f_number: 1.91
- half_field_deg: 38.6
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.9 mm at f/1.91, with a
half field of 38.6 degrees.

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
- Half field: 38.6 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.6153 | air | 0 in the patent, stop |
| 2 | 1.5947 | 0.8499 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 4.9253 | 0.1328 | air | 2 in the patent, asphere |
| 4 | 15.5668 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 4.7611 | 0.1956 | air | 4 in the patent, asphere |
| 6 | 5.7276 | 0.316 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | 9.9446 | 0.3364 | air | 6 in the patent, asphere |
| 8 | -285.0071 | 0.2729 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.4948 | air | 8 in the patent, asphere |
| 10 | -873.6169 | 0.5744 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | -1652.9011 | 0.1695 | air | 10 in the patent, asphere |
| 12 | 2.8422 | 0.6774 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.6045 | 0.429 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4237 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 0.0187 | 0.0022748 | -0.017378 | 0.075126 | -0.19107 | 0.30098 | -0.29438 | 0.17222 | -0.054929 | 0.0071684 |
| 3 | 0 | -0.032845 | 0.013802 | -0.094375 | 0.28391 | -0.52545 | 0.6052 | -0.42217 | 0.16279 | -0.026593 |
| 4 | -72.8314 | -0.054105 | 0.047681 | -0.072269 | 0.31815 | -0.7712 | 1.0839 | -0.88517 | 0.39171 | -0.072351 |
| 5 | -2.1326 | -0.023937 | 0.085681 | -0.10079 | 0.16999 | 0.096151 | -0.81711 | 1.3434 | -0.98929 | 0.29465 |
| 6 | 5.4689 | -0.049375 | -0.0082225 | 0.027759 | -0.30181 | 1.0177 | -1.9694 | 2.2459 | -1.4134 | 0.38201 |
| 7 | -3.9904 | -0.034744 | -0.081843 | 0.39403 | -1.3324 | 2.6817 | -3.408 | 2.6646 | -1.1752 | 0.22515 |
| 8 | -99 | -0.023015 | -0.57182 | 1.968 | -4.4389 | 6.5405 | -6.2333 | 3.7074 | -1.2536 | 0.18334 |
| 9 | 99 | 0.00070218 | -0.38887 | 0.84163 | -1.1448 | 1.0033 | -0.54036 | 0.17158 | -0.029383 | 0.0020789 |
| 10 | -98.9996 | 0.13615 | -0.28454 | 0.32571 | -0.28242 | 0.16274 | -0.058427 | 0.012492 | -0.0014513 | 7.0363e-05 |
| 11 | 99 | 0.060902 | -0.095616 | 0.08199 | -0.059242 | 0.02829 | -0.0082537 | 0.0014272 | -0.00013527 | 5.4422e-06 |
| 12 | -0.9822 | -0.26895 | 0.14718 | -0.071647 | 0.025933 | -0.0060115 | 0.00086407 | -7.4951e-05 | 3.6157e-06 | -7.4998e-08 |
| 13 | -1 | -0.26931 | 0.16946 | -0.089013 | 0.031964 | -0.0074146 | 0.0010856 | -9.6525e-05 | 4.7503e-06 | -9.9168e-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.9 | mm | 0.05 | printed | lens table of Table 26 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
- The patent prints A16 of its surface 2 as 0.42217; -0.42217 is used here, because only then real
  rays come to a focus. The text of the table has a gap where the minus sign should be.
