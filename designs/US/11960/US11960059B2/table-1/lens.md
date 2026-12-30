# Miniature camera lens, 7 elements, 4.34 mm

- lens: US11960059B2/table-1
- source: US11960059B2
- example: Table 1, TABLE-US-00001 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.34
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd from the patent "Optical imaging system".
It has 7 elements and 14 aspheric surfaces. The focal length is 4.34 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.5392 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Field: image heights up to 3.7.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.8148 | 0.8568 | 1.55 / 56.1 | element 1, asphere |
| 2 | 10.8007 | 0.0383 | air | asphere |
| 3 | 6.1313 | 0.23 | 1.69 / 19.4 | element 2, asphere |
| 4 | 3.4408 | 0.3416 | air | asphere |
| 5 | 200.0000 | 0.22 | 1.65 / 23.5 | element 3, asphere |
| 6 | 56.6495 | 0.0301 | air | asphere |
| 7 | 64.2486 | 0.3486 | 1.55 / 56.1 | element 4, asphere |
| 8 | -26.8513 | 0.2146 | air | asphere |
| 9 | 15.9248 | 0.3 | 1.65 / 23.5 | element 5, asphere |
| 10 | 18.3307 | 0.3019 | air | asphere |
| 11 | 9.3919 | 0.56 | 1.55 / 56.1 | element 6, asphere |
| 12 | -7.3993 | 0.2871 | air | asphere |
| 13 | 3.3117 | 0.4896 | 1.56 / 45.5 | element 7, asphere |
| 14 | 1.2605 | 0.4569 | air | asphere |
| 15 | infinity | 0.1156 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.3889 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -1.9296 | 3.3325E-02 | 3.3034E-02 | -1.1925E-01 | 2.5544E-01 | -3.3702E-01 | 2.7429E-01 | -1.3395E-01 | 3.5638E-02 | -3.9794E-03 |
| 2 | -3.906 | -1.3323E-01 | 2.6425E-01 | -4.132E-01 | 5.6259E-01 | -6.2861E-01 | 4.9222E-01 | -2.4228E-01 | 6.6527E-02 | -7.7474E-03 |
| 3 | -2.6684 | -1.5022E-01 | 2.8124E-01 | -4.2108E-01 | 6.4598E-01 | -8.416E-01 | 7.5567E-01 | -4.1242E-01 | 1.227E-01 | -1.5211E-02 |
| 4 | -1.1784 | -3.6836E-02 | 3.5495E-02 | 1.3017E-01 | -6.6091E-01 | 1.5421E+00 | -2.0827E+00 | 1.6412E+00 | -6.8978E-01 | 1.1936E-01 |
| 5 | 0 | -8.3385E-03 | -5.402E-02 | -2.1359E-01 | 9.6018E-01 | -2.2356E+00 | 3.1208E+00 | -2.5975E+00 | 1.2068E+00 | -2.4235E-01 |
| 6 | -0.4172 | 1.666E-01 | -8.7488E-01 | 2.6969E+00 | -6.1212E+00 | 9.074E+00 | -8.6083E+00 | 5.0936E+00 | -1.7065E+00 | 2.4473E-01 |
| 7 | 0 | 1.8179E-01 | -1.0056E+00 | 3.1682E+00 | -6.7303E+00 | 9.0882E+00 | -7.6919E+00 | 3.9684E+00 | -1.1366E+00 | 1.3772E-01 |
| 8 | -0.0176 | 5.9263E-03 | -2.9251E-01 | 7.9586E-01 | -1.3849E+00 | 1.6192E+00 | -1.3125E+00 | 7.2562E-01 | -2.5119E-01 | 4.1476E-02 |
| 9 | -3 | -6.4089E-06 | -2.5029E-01 | 2.6311E-01 | 1.0905E-01 | -5.5114E-01 | 5.6689E-01 | -2.7232E-01 | 5.827E-02 | -3.345E-03 |
| 10 | -0.015 | 7.0747E-02 | -4.3919E-01 | 6.5135E-01 | -5.8149E-01 | 3.3488E-01 | -1.236E-01 | 2.8593E-02 | -3.856E-03 | 2.3549E-04 |
| 11 | -11.9998 | 2.206E-01 | -4.0137E-01 | 4.1415E-01 | -3.4978E-01 | 2.1389E-01 | -8.7848E-02 | 2.2514E-02 | -3.1953E-03 | 1.8982E-04 |
| 12 | -4.2663 | 1.5497E-01 | -4.2596E-02 | -9.1471E-02 | 9.4819E-02 | -4.6259E-02 | 1.3292E-02 | -2.2612E-03 | 2.093E-04 | -8.0945E-06 |
| 13 | -11.9786 | -3.0073E-01 | 2.6264E-01 | -1.9357E-01 | 9.3598E-02 | -2.755E-02 | 4.9626E-03 | -5.3792E-04 | 3.2343E-05 | -8.3112E-07 |
| 14 | -6.1576 | -1.4724E-01 | 9.6757E-02 | -5.1123E-02 | 1.7036E-02 | -3.4057E-03 | 3.9449E-04 | -2.4029E-05 | 5.5139E-07 | 3.6632E-09 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.34 | mm | 0.0452 | printed | TABLE-US-00001 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.646 for 1.65 / 23.5 the focal length is 4.368 mm and the rays meet; with the printed ones it is
  4.302 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
