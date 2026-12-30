# Miniature camera lens, 5 elements, 3.46 mm

- lens: US11662557B2/example-3
- source: US11662557B2
- example: Example 3, in text.md
- type: miniature camera lens
- elements: 5
- surfaces: even asphere
- materials: model glass
- configurations: 1
- object: finite
- focal_length_mm: 3.46
- f_number: not given
- half_field_deg: not given
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 5 elements and 10 aspheric surfaces. The focal length is 3.46 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 462 from surface 1.
- Stop: surface 3.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: not given in the lens table.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.7269 | 0.5575 | 1.633 / 20.4 | element 1, asphere |
| 2 | 2.877 | 0.2036 | air | asphere |
| 3 | infinity | 0.1015 | air | stop in the patent, stop |
| 4 | 1.9817 | 0.5088 | 1.633 / 20.4 | 3 in the patent, element 2, asphere |
| 5 | 2.6718 | 0.575 | air | 4 in the patent, asphere |
| 6 | 31.6851 | 0.5675 | 1.633 / 20.4 | 5 in the patent, element 3, asphere |
| 7 | -3.9953 | 0.5934 | air | 6 in the patent, asphere |
| 8 | -1.0161 | 0.3929 | 1.633 / 20.4 | 7 in the patent, element 4, asphere |
| 9 | -1.1887 | 0.03 | air | 8 in the patent, asphere |
| 10 | 1.4893 | 0.7399 | 1.633 / 20.4 | 9 in the patent, element 5, asphere |
| 11 | 1.3791 | 0.5398 | air | 10 in the patent, asphere |
| 12 | infinity | 0.21 | 1.517 / 64.2 | 11 in the patent |
| 13 | infinity | 0.58 | air | 12 in the patent, to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 |
|---|---|---|---|---|---|---|---|---|
| 1 | -2.7534 | -6.4646E-03 | 4.785E-03 | 7.4552E-04 | -2.5798E-03 | 1.0405E-03 | -1.5427E-04 | 0 |
| 2 | -11.6425 | -2.3842E-02 | 4.0408E-03 | -1.6229E-03 | 1.3805E-04 | -3.7593E-05 | 0 | 0 |
| 4 | -11.6995 | 9.5075E-02 | -1.6068E-01 | 1.3843E-01 | -9.486E-02 | 4.5987E-02 | -1.5098E-02 | 3.1569E-03 |
| 5 | 0.0058 | -1.9571E-02 | -7.6945E-02 | 1.4762E-01 | -2.4248E-01 | 2.4431E-01 | -1.5125E-01 | 5.5971E-02 |
| 6 | -72.7368 | -5.1932E-02 | 4.439E-02 | -1.5569E-01 | 2.1893E-01 | -1.9773E-01 | 1.0149E-01 | -2.6265E-02 |
| 7 | 0 | -2.6116E-02 | -5.4676E-02 | 8.5933E-02 | -8.9316E-02 | 4.8865E-02 | -1.206E-02 | 6.2304E-04 |
| 8 | -1 | 2.9939E-01 | -4.8565E-01 | 5.4621E-01 | -4.1377E-01 | 2.1957E-01 | -7.6078E-02 | 1.5333E-02 |
| 9 | -0.9265 | 6.6937E-02 | -4.1243E-02 | -3.1449E-03 | 4.5038E-02 | -4.6088E-02 | 2.5675E-02 | -8.4675E-03 |
| 10 | -3.0467 | -1.157E-01 | 9.6893E-02 | -6.5342E-02 | 2.9289E-02 | -8.783E-03 | 1.7289E-03 | -2.1172E-04 |
| 11 | -1.6613 | -1.3975E-01 | 9.2559E-02 | -4.7597E-02 | 1.6626E-02 | -3.8554E-03 | 5.7691E-04 | -5.3111E-05 |

| surface | A18 | A20 |
|---|---|---|
| 1 | 0 | 0 |
| 2 | 0 | 0 |
| 4 | -3.4536E-04 | 0 |
| 5 | -1.1345E-02 | 9.6839E-04 |
| 6 | 2.6648E-03 | 0 |
| 7 | 2.2105E-04 | -2.7514E-05 |
| 8 | -1.5098E-03 | 4.648E-05 |
| 9 | 1.5042E-03 | -1.0887E-04 |
| 10 | 1.4518E-05 | -4.2418E-07 |
| 11 | 2.7212E-06 | -5.9136E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.46 | mm | 0.0138 | printed | lens table of Example 3 in text.md |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The table was read by a program and not by a person. The lens was taken because the printed focal
  length follows from it. No other printed number was compared by the program.
