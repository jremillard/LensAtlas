# Miniature camera lens, 6 elements, 4.22 mm, f/1.8

- lens: US11573402B2/table-23
- source: US11573402B2
- example: Table 23, TABLE-US-00023 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 4.22
- f_number: 1.8
- half_field_deg: 40.2
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
assembly". It has 6 elements and 12 aspheric surfaces. The focal length is 4.22 mm at f/1.8, with a
half field of 40.2 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.48 behind surface 1, as printed in the patent.
- F-number 1.8 (focal length divided by entrance pupil diameter).
- Half field: 40.2 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.5761 | 0.7377 | 1.55 / 56.1 | element 1, asphere |
| 2 | 6.6088 | 0.0689 | air | asphere |
| 3 | 6.4722 | 0.2136 | 1.67 / 20.4 | element 2, asphere |
| 4 | 3.0168 | 0.33 | air | asphere |
| 5 | 10.3773 | 0.3953 | 1.55 / 56.1 | element 3, asphere |
| 6 | 24.6066 | 0.1999 | air | asphere |
| 7 | 13.7750 | 0.2747 | 1.67 / 20.4 | element 4, asphere |
| 8 | 8.1339 | 0.3748 | air | asphere |
| 9 | 20.2183 | 0.5763 | 1.55 / 56.1 | element 5, asphere |
| 10 | -1.8624 | 0.5504 | air | asphere |
| 11 | -1.6082 | 0.365 | 1.55 / 56.1 | element 6, asphere |
| 12 | 5.6915 | 0.1332 | air | asphere |
| 13 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.4602 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -0.9599 | 3.235E-02 | 1.2835E-02 | 1.5356E-02 | -1.2721E-01 | 3.6214E-01 | -5.2818E-01 | 4.247E-01 | -1.7907E-01 | 3.0425E-02 |
| 2 | 1.0619 | -1.4495E-01 | 2.5591E-01 | -1.8342E-01 | -3.9925E-01 | 1.5362E+00 | -2.4368E+00 | 2.1207E+00 | -9.7925E-01 | 1.8727E-01 |
| 3 | -0.0626 | -2.3653E-01 | 4.6069E-01 | -2.5783E-01 | -9.7043E-01 | 3.3158E+00 | -5.1473E+00 | 4.5192E+00 | -2.1405E+00 | 4.2554E-01 |
| 4 | 1.1193 | -1.2528E-01 | 1.9091E-01 | 8.4586E-01 | -5.461E+00 | 1.6077E+01 | -2.7843E+01 | 2.8797E+01 | -1.641E+01 | 3.9789E+00 |
| 5 | 23.9968 | -7.3489E-02 | -3.943E-01 | 2.7931E+00 | -1.1338E+01 | 2.7472E+01 | -4.1436E+01 | 3.8034E+01 | -1.944E+01 | 4.2408E+00 |
| 6 | 80 | -1.7422E-01 | 7.5858E-02 | 3.0097E-01 | -1.8953E+00 | 4.3614E+00 | -5.7411E+00 | 4.4988E+00 | -1.9229E+00 | 3.4075E-01 |
| 7 | -64.4979 | -3.4181E-01 | 1.8941E-01 | 3.0194E-01 | -1.5023E+00 | 2.7389E+00 | -2.9031E+00 | 1.9395E+00 | -7.4746E-01 | 1.2295E-01 |
| 8 | 29.8814 | -3.2786E-01 | 1.9701E-01 | 4.5788E-03 | -3.5164E-01 | 6.1242E-01 | -5.4682E-01 | 2.8865E-01 | -8.5359E-02 | 1.0786E-02 |
| 9 | 80 | -1.0303E-01 | -6.1173E-02 | 1.0868E-01 | -1.4519E-01 | 1.2509E-01 | -5.7336E-02 | 9.6542E-03 | 1.2768E-03 | -4.4587E-04 |
| 10 | -0.9227 | 3.3831E-02 | -7.3229E-02 | 8.1462E-02 | -7.4813E-02 | 5.2353E-02 | -2.1988E-02 | 5.1798E-03 | -6.3565E-04 | 3.167E-05 |
| 11 | -4.5231 | -1.2306E-01 | 9.3168E-02 | -5.1387E-02 | 2.2184E-02 | -6.3424E-03 | 1.1331E-03 | -1.2207E-04 | 7.2758E-06 | -1.8473E-07 |
| 12 | 0.9598 | -9.3635E-02 | 5.6251E-02 | -2.8276E-02 | 9.4926E-03 | -2.123E-03 | 3.115E-04 | -2.8869E-05 | 1.5334E-06 | -3.537E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 4.22 | mm | 0.0645 | printed | TABLE-US-00023 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.546 for 1.55 / 56.1,
  1.667 for 1.67 / 20.4 the focal length is 4.221 mm and the rays meet; with the printed ones it is
  4.163 mm. These finer indices are those of common plastics and glasses with the same Abbe number,
  our choice.
