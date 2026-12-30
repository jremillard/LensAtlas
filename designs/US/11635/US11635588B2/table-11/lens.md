# Camera lens, 6 elements, 4.57 mm

- lens: US11635588B2/table-11
- source: US11635588B2
- example: Table 11, in text.md
- type: camera lens
- elements: 6
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.57
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens assembly".
It has 6 elements with 12 aspheric surfaces. The focal length is 4.57 mm.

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
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | infinity | -0.5752 | air | 0 in the patent, stop |
| 2 | 1.6072 | 0.8137 | 1.55 / 56.1 | 1 in the patent, element 1, asphere |
| 3 | 5.1741 | 0.1278 | air | 2 in the patent, asphere |
| 4 | 21.4708 | 0.25 | 1.67 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 6.9184 | 0.2608 | air | 4 in the patent, asphere |
| 6 | -333.3333 | 0.3211 | 1.55 / 56.1 | 5 in the patent, element 3, asphere |
| 7 | -33.118 | 0.1291 | air | 6 in the patent, asphere |
| 8 | 173.2063 | 0.2673 | 1.65 / 23.5 | 7 in the patent, element 4, asphere |
| 9 | 500 | 0.5167 | air | 8 in the patent, asphere |
| 10 | 16.4179 | 0.6506 | 1.67 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 31.0357 | 0.1544 | air | 10 in the patent, asphere |
| 12 | 3.5375 | 0.7724 | 1.64 / 55.7 | 11 in the patent, element 6, asphere |
| 13 | 1.8103 | 0.4169 | air | 12 in the patent, asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | 13 in the patent |
| 15 | infinity | 0.4118 | air | 14 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 2 | 0.0079 | -5.0263E-03 | 3.3461E-02 | -9.2938E-02 | 1.5159E-01 | -1.3381E-01 | 4.7352E-02 | 1.2293E-02 |
| 3 | 0 | -3.3674E-02 | 1.4209E-02 | -1.1702E-01 | 3.9637E-01 | -7.7646E-01 | 9.3089E-01 | -6.7594E-01 |
| 4 | 30.2176 | -5.6826E-02 | 8.3535E-02 | -3.065E-01 | 1.1589E+00 | -2.4714E+00 | 3.1697E+00 | -2.4325E+00 |
| 5 | 2.7171 | -1.4124E-02 | 2.9423E-02 | 1.6995E-01 | -7.6358E-01 | 2.2707E+00 | -4.0835E+00 | 4.3731E+00 |
| 6 | -99 | -1.3417E-02 | -2.8739E-01 | 1.6391E+00 | -6.348E+00 | 1.5143E+01 | -2.2712E+01 | 2.0859E+01 |
| 7 | 99 | -4.0249E-03 | -2.9192E-01 | 1.1564E+00 | -3.1936E+00 | 5.5829E+00 | -6.3542E+00 | 4.5722E+00 |
| 8 | 0 | -6.0643E-02 | -2.2429E-01 | 6.3448E-01 | -1.0568E+00 | 1.1147E+00 | -7.7629E-01 | 3.7421E-01 |
| 9 | 0 | -2.8299E-02 | -2.7118E-01 | 6.8257E-01 | -1.0022E+00 | 9.4651E-01 | -5.4737E-01 | 1.8376E-01 |
| 10 | -72.7749 | 6.2862E-02 | -9.0847E-02 | -2.8835E-02 | 1.2275E-01 | -1.1924E-01 | 6.0964E-02 | -1.7567E-02 |
| 11 | 81.4766 | 9.6394E-02 | -1.1471E-01 | 5.7029E-02 | -1.6371E-02 | 2.008E-03 | 2.2758E-04 | -1.1156E-04 |
| 12 | -0.6844 | -1.1902E-01 | 1.304E-02 | 3.4704E-03 | -1.249E-03 | 2.0285E-04 | -2.3005E-05 | 1.8799E-06 |
| 13 | -1.0013 | -1.6814E-01 | 7.413E-02 | -2.9544E-02 | 8.2045E-03 | -1.4843E-03 | 1.7071E-04 | -1.1992E-05 |

| surface | A18 | A20 |
|---|---|---|
| 2 | -1.4791E-02 | 3.0526E-03 |
| 3 | 2.72E-01 | 4.6432E-02 |
| 4 | 1.032E+00 | -1.8565E-01 |
| 5 | -2.5768E+00 | 6.5583E-01 |
| 6 | -1.0729E+01 | 2.3734E+00 |
| 7 | -1.8847E+00 | 3.3902E-01 |
| 8 | -1.1991E-01 | 1.7903E-02 |
| 9 | -3.2467E-02 | 2.2893E-03 |
| 10 | 2.6873E-03 | -1.6958E-04 |
| 11 | 1.4024E-05 | -6.1845E-07 |
| 12 | -9.4568E-08 | 2.0933E-09 |
| 13 | 4.6915E-07 | -7.8553E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.57 | mm | 0.0183 | printed | lens table of Table 11 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it, at every position if there are several, and because another printed number
  agrees or real rays focus.
