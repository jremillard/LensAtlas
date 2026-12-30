# Miniature camera lens, 7 elements, 4.2 mm, f/1.79

- lens: US10942336B2/table-1
- source: US10942336B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.2
- f_number: 1.79
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Camera lens assembly".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.2 mm at f/1.79.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.295 behind surface 1, as printed in the patent.
- F-number 1.79 (focal length divided by entrance pupil diameter).
- Field: image heights up to 3.46.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8275 | 0.4502 | 1.54 / 56.1 | element 1, asphere |
| 2 | 3.5328 | 0.1855 | air | asphere |
| 3 | 4.2279 | 0.4309 | 1.54 / 56.1 | element 2, asphere |
| 4 | -6.9708 | 0.03 | air | asphere |
| 5 | 10.8664 | 0.258 | 1.66 / 20.4 | element 3, asphere |
| 6 | 2.7719 | 0.3626 | air | asphere |
| 7 | -24.6688 | 0.25 | 1.64 / 23.5 | element 4, asphere |
| 8 | -6.2128 | 0.0904 | air | asphere |
| 9 | -5.0274 | 0.3163 | 1.64 / 23.5 | element 5, asphere |
| 10 | -9.0025 | 0.2645 | air | asphere |
| 11 | 4.9575 | 0.5252 | 1.64 / 23.5 | element 6, asphere |
| 12 | 6.0503 | 0.3045 | air | asphere |
| 13 | 2.1645 | 0.582 | 1.54 / 56.1 | element 7, asphere |
| 14 | 1.3857 | 0.27 | air | asphere |
| 15 | infinity | 0.3 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.5491 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -12.3169 | 2.2261E-01 | -3.2755E-01 | 4.0141E-01 | -3.8468E-01 | 1.9609E-01 | 4.996E-03 | -8.0708E-02 | 4.9884E-02 | -1.0373E-02 |
| 2 | -20.2402 | 2.6218E-04 | -1.1789E-01 | 2.4437E-01 | -5.7925E-01 | 9.8217E-01 | -1.0389E+00 | 6.6604E-01 | -2.3552E-01 | 3.512E-02 |
| 3 | -16.8635 | -3.8707E-02 | -1.6498E-02 | -7.964E-02 | 2.4714E-01 | -2.1793E-01 | 6.5652E-02 | 3.1068E-02 | -3.2045E-02 | 8.016E-03 |
| 4 | -18.1535 | -5.8394E-02 | 1.5273E-01 | -6.0227E-01 | 1.332E+00 | -1.7391E+00 | 1.3512E+00 | -5.972E-01 | 1.309E-01 | -8.9617E-03 |
| 5 | 70.4206 | -8.688E-02 | 2.727E-01 | -9.6314E-01 | 2.2204E+00 | -3.3611E+00 | 3.2253E+00 | -1.8653E+00 | 5.956E-01 | -8.1332E-02 |
| 6 | -24.0313 | 8.0721E-02 | -9.8422E-02 | 1.6726E-01 | -2.787E-01 | 3.0103E-01 | -1.3247E-01 | -5.1995E-02 | 8.9831E-02 | -2.9444E-02 |
| 7 | -99 | -5.2828E-02 | 9.8315E-03 | -1.49E-01 | 7.5039E-01 | -1.8674E+00 | 2.6281E+00 | -2.1633E+00 | 9.7547E-01 | -1.8574E-01 |
| 8 | -99 | -8.5319E-02 | -3.9493E-03 | -2.1294E-03 | 2.3324E-01 | -6.4357E-01 | 8.1359E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 9 | -99 | -8.5109E-02 | 2.0862E-03 | 8.5099E-04 | 2.3401E-01 | -6.4375E-01 | 8.136E-01 | -5.5072E-01 | 1.9603E-01 | -2.983E-02 |
| 10 | -775.0295 | -8.8702E-02 | 3.0144E-02 | -1.4192E-01 | 3.5765E-01 | -4.4402E-01 | 3.1184E-01 | -1.2225E-01 | 2.4345E-02 | -1.8652E-03 |
| 11 | -124.7966 | 1.8519E-01 | -4.6717E-01 | 6.4843E-01 | -7.3105E-01 | 5.9194E-01 | -3.2166E-01 | 1.0927E-01 | -2.0658E-02 | 1.6458E-03 |
| 12 | -37.8396 | 4.1308E-02 | -3.4013E-02 | -3.2519E-02 | 4.5445E-02 | -2.5459E-02 | 8.0478E-03 | -1.4705E-03 | 1.4366E-04 | -5.7703E-06 |
| 13 | -2.657 | -2.5245E-01 | 1.3735E-01 | -5.9682E-02 | 1.9844E-02 | -4.2708E-03 | 5.295E-04 | -3.0892E-05 | 1.3552E-07 | 4.4158E-08 |
| 14 | -4.1622 | -1.3255E-01 | 7.1056E-02 | -3.1808E-02 | 1.0282E-02 | -2.3232E-03 | 3.6407E-04 | -3.8023E-05 | 2.3686E-06 | -6.5792E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.2 | mm | 0.0717 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 56.1,
  1.639 for 1.64 / 23.5, 1.661 for 1.66 / 20.4 the focal length is 4.208 mm and the rays meet; with
  the printed ones it is 4.263 mm. These finer indices are those of common plastics and glasses with
  the same Abbe number, our choice.
