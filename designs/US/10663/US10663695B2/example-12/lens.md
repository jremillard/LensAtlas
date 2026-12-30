# Miniature camera lens, 5 elements, 3.47 mm, f/1.8

- lens: US10663695B2/example-12
- source: US10663695B2
- example: Example 12, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.47
- f_number: 1.8
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by KANTATSU CO., LTD. from the patent "Imaging lens". It has 5 elements and
12 aspheric surfaces. The focal length is 3.47 mm at f/1.8.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).
- The patent prints 1 + K. The table below has K.

## System

- Object at infinity.
- Stop: not given. Use surface 1. No expected value depends on it.
- Entrance pupil diameter: focal length divided by F-number.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.4116 | air |  |
| 2 | 1.1656 | 0.67 | 1.439 / 94.95 | element 1, asphere |
| 3 | 3.2584 | 0.0323 | air | asphere |
| 4 | 2.4999 | 0.22 | 1.65 / 21.54 | element 2, asphere |
| 5 | 2.284 | 0.3256 | air | asphere |
| 6 | 7.1913 | 0.3076 | 1.535 / 55.66 | element 3, asphere |
| 7 | 13.3005 | 0.2437 | air | asphere |
| 8 | -2.0572 | 0.3377 | 1.535 / 55.66 | element 4, asphere |
| 9 | -1.1708 | 0.02 | air | asphere |
| 10 | infinity | 0.275 | 1.65 / 21.54 | asphere |
| 11 | infinity | 0.1618 | air | asphere |
| 12 | 52.8885 | 0.45 | 1.535 / 55.66 | element 5, asphere |
| 13 | 1.4558 | 0.1508 | air | asphere |
| 14 | infinity | 0.21 | 1.517 / 64.2 |  |
| 15 | infinity | 0.601 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0 | 8.86328E-03 | -1.410589E-01 | 5.800478E-01 | -1.281237E+00 | 1.395876E+00 | -6.265311E-01 | 0 |
| 3 | 0 | -2.704228E-01 | 2.542842E-01 | 7.555125E-01 | -2.506911E+00 | 2.466285E+00 | -8.611065E-01 | 0 |
| 4 | 0 | -2.474858E-01 | 2.855587E-01 | 5.367667E-01 | -1.616293E+00 | 1.23933E+00 | -1.685844E-01 | 0 |
| 5 | 0 | -6.197325E-02 | 4.321159E-01 | -1.892535E+00 | 6.925819E+00 | -1.165431E+01 | 7.696204E+00 | 0 |
| 6 | 0 | -1.698988E-01 | 9.625543E-03 | -4.083891E-01 | 4.810476E-01 | -1.954338E-02 | -1.241528E-01 | 0 |
| 7 | 0 | -9.159046E-02 | 1.353374E-01 | -1.205936E+00 | 3.022889E+00 | -4.806486E+00 | 4.232884E+00 | -1.429458E+00 |
| 8 | 0 | 2.198821E-02 | 6.632746E-01 | -1.243639E+00 | 8.065024E-01 | -1.890639E-01 | 4.038676E-02 | -1.973331E-02 |
| 9 | -4 | 1.159443E-01 | -1.255641E-01 | 2.494593E-01 | -1.763941E-01 | 1.121539E-02 | 2.839229E-02 | -7.525058E-03 |
| 10 | 0 | 2.907981E-01 | -7.384701E-01 | 7.088927E-01 | -4.83972E-01 | 2.408469E-01 | -6.863161E-02 | 7.925794E-03 |
| 11 | 0 | 2.071839E-01 | -4.71764E-01 | 3.801695E-01 | -1.881558E-01 | 6.286589E-02 | -1.237241E-02 | 1.032907E-03 |
| 12 | 0 | -2.981961E-01 | 1.672173E-01 | -1.8847E-02 | -1.204049E-02 | 4.949415E-03 | -7.391617E-04 | 4.119562E-05 |
| 13 | -12 | -1.577371E-01 | 8.470233E-02 | -2.783221E-02 | 4.587396E-03 | -2.356925E-04 | -4.023743E-05 | 5.59562E-06 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.47 | mm | 0.0139 | printed | lens table of Example 12 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
