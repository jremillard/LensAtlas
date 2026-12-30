# Miniature camera lens, 6 elements, 3.56 mm

- lens: US11886039B2/table-13
- source: US11886039B2
- example: Table 13, TABLE-US-00013 in text.md
- type: miniature camera lens
- elements: 6
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 3.56
- half_field_deg: 42.1
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 6 elements and 12 aspheric surfaces. The focal length is 3.56 mm.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.3489 behind surface 1, as printed in the patent.
- F-number: not given in the lens table. No expected value depends on it. Use F/4 for drawings.
- Half field: 42.1 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 1.1987 | 0.573 | 1.55 / 56.1 | element 1, asphere |
| 2 | 4.8663 | 0.0776 | air | asphere |
| 3 | -6.9424 | 0.2 | 1.68 / 19.2 | element 2, asphere |
| 4 | 20.9740 | 0.1867 | air | asphere |
| 5 | 8.6008 | 0.193 | 1.65 / 23.5 | element 3, asphere |
| 6 | 9.2638 | 0.3054 | air | asphere |
| 7 | -7.0325 | 0.326 | 1.55 / 56.1 | element 4, asphere |
| 8 | -4.7042 | 0.3929 | air | asphere |
| 9 | 3.8909 | 0.383 | 1.62 / 25.9 | element 5, asphere |
| 10 | -5918.0900 | 0.4989 | air | asphere |
| 11 | -1.4317 | 0.3579 | 1.54 / 55.7 | element 6, asphere |
| 12 | 15.3610 | 0.1037 | air | asphere |
| 13 | infinity | 0.11 | 1.52 / 64.2 | filter or cover glass |
| 14 | infinity | 0.29 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | 0 | 1.742E-03 | 3.247E-02 | -1.4654E-01 | 4.4321E-01 | -8.4892E-01 | 8.9183E-01 | -5.015E-01 | 0 | 0 |
| 2 | 0 | -8.884E-02 | 3.3112E-02 | 1.0195E-01 | -7.3589E-01 | 1.8591E+00 | -3.3262E+00 | 4.2613E+00 | -2.4589E+00 | 0 |
| 3 | 0 | -1.565E-02 | 3.1298E-01 | -2.512E-02 | -1.7422E+00 | 6.1245E+00 | -1.1413E+01 | 1.2794E+01 | -6.1219E+00 | 0 |
| 4 | 0 | 2.7343E-02 | 6.052E-01 | -1.7213E+00 | 6.7759E+00 | -2.0425E+01 | 3.9329E+01 | -4.1265E+01 | 1.9381E+01 | 0 |
| 5 | 0 | -3.7574E-01 | 9.3332E-01 | -8.8647E+00 | 5.9878E+01 | -2.6914E+02 | 7.7184E+02 | -1.3602E+03 | 1.3414E+03 | -5.6621E+02 |
| 6 | 0 | -2.6119E-01 | 6.8376E-02 | 4.0562E-01 | -2.7361E+00 | 7.8886E+00 | -1.2368E+01 | 1.0468E+01 | -3.5156E+00 | 0 |
| 7 | -28.5826 | -1.0589E-01 | -2.8923E-01 | 1.1283E+00 | -2.0649E+00 | 1.9843E+00 | -3.9906E-01 | -9.7818E-01 | 8.1985E-01 | -1.9543E-01 |
| 8 | -24.1605 | -1.0947E-01 | -4.3249E-01 | 1.5679E+00 | -3.0192E+00 | 3.8201E+00 | -3.0113E+00 | 1.4E+00 | -3.5096E-01 | 3.6595E-02 |
| 9 | -51.086 | 1.5152E-01 | -5.0214E-01 | 5.4351E-01 | -4.0432E-01 | 1.8804E-01 | -4.766E-02 | 4.839E-03 | 2.84E-04 | -7.6E-05 |
| 10 | 95 | 1.8195E-01 | -3.8907E-01 | 3.0654E-01 | -1.414E-01 | 2.6039E-02 | 7.687E-03 | -5.14E-03 | 1.022E-03 | -7.2E-05 |
| 11 | -1.4223 | -1.922E-02 | -2.488E-02 | 4.0093E-02 | -1.621E-02 | 2.919E-03 | -1.8E-04 | -1.8E-05 | 3.34E-06 | -1.5E-07 |
| 12 | 21.4768 | -1.4669E-01 | 8.954E-02 | -4.296E-02 | 1.6351E-02 | -4.45E-03 | 7.57E-04 | -7.3E-05 | 3.44E-06 | -5.5E-08 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 3.56 | mm | 0.0522 | printed | TABLE-US-00013 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.535 for 1.54 / 55.7,
  1.546 for 1.55 / 56.1, 1.619 for 1.62 / 25.9, 1.646 for 1.65 / 23.5, 1.678 for 1.68 / 19.2 the
  focal length is 3.562 mm and the rays meet; with the printed ones it is 3.515 mm. These finer
  indices are those of common plastics and glasses with the same Abbe number, our choice.
