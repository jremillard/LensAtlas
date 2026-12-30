# Miniature camera lens, 6 elements, 6.33 mm

- lens: US11650398B2/table-7
- source: US11650398B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 6.33
- half_field_deg: 24.7
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 6 elements and 12 aspheric surfaces. The focal length is 6.33 mm, with a half field of 24.7
degrees.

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
- Half field: 24.7 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 2.3106 | 0.2856 | 1.55 / 56.1 | element 1, asphere |
| 2 | 3.1181 | 0.1 | air | asphere |
| 3 | 1.8758 | 0.6356 | 1.55 / 56.1 | element 2, asphere |
| 4 | 10.7737 | 0.03 | air | asphere |
| 5 | 6.4582 | 0.285 | 1.67 / 20.4 | element 3, asphere |
| 6 | 2.4266 | 0.2931 | air | asphere |
| 7 | infinity | 0.2893 | air |  |
| 8 | 67.0594 | 0.2375 | 1.55 / 56.1 | element 4, asphere |
| 9 | 15.5144 | 0.8647 | air | asphere |
| 10 | -6.0924 | 0.411 | 1.67 / 20.4 | element 5, asphere |
| 11 | -3.5638 | 0.4754 | air | asphere |
| 12 | 11.3341 | 0.3265 | 1.55 / 56.1 | element 6, asphere |
| 13 | 2.6914 | 1.3512 | air | asphere |
| 14 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 15 | infinity | 0.3051 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 2.7821E-03 | -7.7176E-02 | 2.8268E-01 | -6.1032E-01 | 7.8386E-01 | -5.9899E-01 | 2.664E-01 | -6.34E-02 | 6.1874E-03 |
| 2 | 0 | 9.2846E-03 | -1.2277E-01 | 5.3429E-01 | -1.3799E+00 | 2.1275E+00 | -1.9513E+00 | 1.0442E+00 | -3.0154E-01 | 3.6323E-02 |
| 3 | -0.1729 | 7.7474E-03 | 2.3642E-02 | -1.8443E-01 | 6.4502E-01 | -1.3649E+00 | 1.7785E+00 | -1.3767E+00 | 5.7211E-01 | -9.7813E-02 |
| 4 | 9.0961 | -6.168E-02 | -4.6917E-03 | 8.2662E-01 | -3.1287E+00 | 5.9401E+00 | -6.6294E+00 | 4.3716E+00 | -1.569E+00 | 2.3486E-01 |
| 5 | 24.9691 | -4.9856E-02 | 4.1513E-02 | 5.854E-01 | -2.1516E+00 | 3.6856E+00 | -3.4958E+00 | 1.7837E+00 | -3.8375E-01 | 0 |
| 6 | 3.4527 | 5.1814E-03 | 2.7266E-02 | -1.73E-01 | 1.9356E+00 | -8.0738E+00 | 1.7781E+01 | -2.1898E+01 | 1.4444E+01 | -3.9993E+00 |
| 8 | 99 | -9.8394E-02 | -2.0906E-01 | 1.3836E+00 | -4.8955E+00 | 1.1248E+01 | -1.6308E+01 | 1.4567E+01 | -7.2455E+00 | 1.5204E+00 |
| 9 | 91.5521 | -9.8057E-02 | -2.197E-01 | 1.2809E+00 | -4.2287E+00 | 8.9521E+00 | -1.1834E+01 | 9.482E+00 | -4.1753E+00 | 7.7041E-01 |
| 10 | 19.0387 | 3.5429E-02 | -2.0079E-01 | 4.1183E-01 | -7.8207E-01 | 9.6056E-01 | -7.5671E-01 | 3.5837E-01 | -9.0744E-02 | 9.3597E-03 |
| 11 | 0 | 5.3318E-02 | -1.2563E-01 | 1.3361E-01 | -1.4483E-01 | 1.0398E-01 | -4.9644E-02 | 1.4785E-02 | -2.3988E-03 | 1.594E-04 |
| 12 | 6.7017 | -1.9279E-01 | 6.7324E-02 | -3.249E-02 | 2.3506E-02 | -1.9166E-02 | 8.0668E-03 | -1.674E-03 | 1.6819E-04 | -6.5788E-06 |
| 13 | -3.4883 | -2.1526E-01 | 1.1898E-01 | -5.9071E-02 | 2.0815E-02 | -5.0789E-03 | 7.9234E-04 | -7.3065E-05 | 3.5877E-06 | -7.1888E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 6.33 | mm | 0.0947 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 6.333 mm and the rays meet; with the printed ones it is
  6.245 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
