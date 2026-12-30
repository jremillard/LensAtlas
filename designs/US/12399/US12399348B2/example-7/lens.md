# Miniature camera lens, 5 elements, 2.02 mm

- lens: US12399348B2/example-7
- source: US12399348B2
- example: Example 7, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 2.02
- f_number: 2.28
- half_field_deg: 52.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optics Co., Ltd from the patent "Camera lens group". It
has 5 elements and 10 aspheric surfaces. The focal length is 2.02 mm.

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
- Half field: 52.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | 0.18 | air | 0 in the patent, stop |
| 2 | 6.2242 | 0.3453 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 8.9564 | 0.026 | air | 2 in the patent, asphere |
| 4 | 18.5694 | 0.2763 | 1.55 / 56.1 | 3 in the patent, element 2, asphere |
| 5 | -2.3866 | 0.025 | air | 4 in the patent, asphere |
| 6 | 1.214 | 0.21 | 1.68 / 19.2 | 5 in the patent, element 3, asphere |
| 7 | 1.0954 | 0.2718 | air | 6 in the patent, asphere |
| 8 | -1.9105 | 0.85 | 1.55 / 56.1 | 7 in the patent, element 4, asphere |
| 9 | -0.6607 | 0.022 | air | 8 in the patent, asphere |
| 10 | 1.0956 | 0.3463 | 1.68 / 19.2 | 9 in the patent, element 5, asphere |
| 11 | 0.5308 | 0.5623 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.52 / 64.2 | 11 in the patent |
| 13 | infinity | 0.3282 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | -39.9156 | -5.8978E-01 | 7.0649E+00 | -1.1905E+02 | 1.1974E+03 | -7.7432E+03 | 3.1914E+04 | -7.9937E+04 |
| 3 | 93.921 | 7.0895E-02 | -4.4775E+00 | -9.1856E+01 | 9.4416E+02 | -4.1818E+03 | 1.089E+04 | -1.7168E+04 |
| 4 | -99.0022 | 1.3333E+00 | -6.1182E+00 | -6.6335E+01 | 5.7812E+02 | -1.9516E+03 | 3.6218E+03 | -3.9124E+03 |
| 5 | 3.6238 | 9.1592E-01 | 2.2162E+00 | -3.2969E+01 | 1.4496E+02 | -3.6874E+02 | 5.822E+02 | -5.5716E+02 |
| 6 | -1.3973 | -3.0573E-01 | 1.9898E-02 | -5.6401E+00 | 3.4206E+01 | -8.9544E+01 | 1.2482E+02 | -9.6622E+01 |
| 7 | -3.9401 | -1.1511E-01 | 3.684E-01 | -5.1326E+00 | 2.1454E+01 | -4.5541E+01 | 5.5767E+01 | -4.0103E+01 |
| 8 | 1.5974 | 4.0875E-01 | 5.4593E-01 | -1.9558E+00 | 7.1719E-01 | 5.332E+00 | -1.0729E+01 | 9.2828E+00 |
| 9 | -2.7504 | -2.0127E-01 | 3.8874E-01 | -9.3632E-01 | 1.8899E+00 | -2.099E+00 | 8.9824E-01 | 3.4943E-01 |
| 10 | -0.5753 | -7.4893E-01 | 1.4759E+00 | -3.4879E+00 | 5.758E+00 | -6.2984E+00 | 4.4165E+00 | -1.8961E+00 |
| 11 | -3.859 | -7.7496E-02 | -9.9233E-02 | 2.2714E-01 | -2.4454E-01 | 1.5683E-01 | -6.1838E-02 | 1.4651E-02 |

| surface | A18 | A20 |
|---|---|---|
| 2 | 1.0997E+05 | -6.3524E+04 |
| 3 | 1.5014E+04 | -5.5431E+03 |
| 4 | 2.3188E+03 | -5.8476E+02 |
| 5 | 2.9436E+02 | -6.5528E+01 |
| 6 | 3.9434E+01 | -6.6662E+00 |
| 7 | 1.5844E+01 | -2.6704E+00 |
| 8 | -3.9431E+00 | 6.7156E-01 |
| 9 | -4.541E-01 | 1.1534E-01 |
| 10 | 4.5111E-01 | -4.5324E-02 |
| 11 | -1.9162E-03 | 1.0652E-04 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 2.02 | mm | 0.0279 | printed | text of the example in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
- Focal length: the table gives 1.999 mm and the patent prints 2.02. The indices are printed with
  two decimals only, which explains the difference. The tolerance of the expected value is wide
  enough for this.
