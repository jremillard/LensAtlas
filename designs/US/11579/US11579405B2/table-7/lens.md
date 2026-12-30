# Miniature camera lens, 7 elements, 8.9 mm, f/1.97

- lens: US11579405B2/table-7
- source: US11579405B2
- example: Table 7, TABLE-US-00007 in text.md
- type: miniature camera lens
- elements: 7
- surfaces: sphere, even asphere
- materials: model glass
- configurations: 1
- object: infinity
- focal_length_mm: 8.9
- f_number: 1.97
- half_field_deg: 41.5
- wavelength_um: 0.5876
- reading: program

## Description

A miniature camera lens by Zhejiang Sunny Optical Co., Ltd. from the patent "Optical imaging lens
group". It has 7 elements and 14 aspheric surfaces. The focal length is 8.9 mm at f/1.97, with a
half field of 41.5 degrees.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface.
- Index and Abbe number are at the d line (587.6 nm).
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at infinity.
- Stop: 0.9481 behind surface 1, as printed in the patent.
- F-number 1.97 (focal length divided by entrance pupil diameter).
- Half field: 41.5 degrees.
- Image plane at the printed distance, the last thickness.

## Prescription

| surface | radius | thickness | material | remarks |
|---|---|---|---|---|
| 1 | 3.1168 | 1.0942 | 1.55 / 56.1 | element 1, asphere |
| 2 | 13.2606 | 0.2515 | air | asphere |
| 3 | 19.2222 | 0.4149 | 1.67 / 19.2 | element 2, asphere |
| 4 | 7.2668 | 0.3967 | air | asphere |
| 5 | 14.7157 | 0.4076 | 1.55 / 56.1 | element 3, asphere |
| 6 | 20.7206 | 0.4385 | air | asphere |
| 7 | 215.7908 | 0.4464 | 1.67 / 20.4 | element 4, asphere |
| 8 | 33.3190 | 0.6934 | air | asphere |
| 9 | 19.7999 | 0.7693 | 1.65 / 23.5 | element 5, asphere |
| 10 | 12.9079 | 0.707 | air | asphere |
| 11 | 4.9790 | 0.9745 | 1.55 / 56.1 | element 6, asphere |
| 12 | 230.0000 | 1.7593 | air | asphere |
| 13 | -4.3543 | 0.6444 | 1.54 / 55.9 | element 7, asphere |
| 14 | 11.4616 | 0.4987 | air | asphere |
| 15 | infinity | 0.21 | 1.52 / 64.2 | filter or cover glass |
| 16 | infinity | 0.2864 | air | to the image |

Materials are index / Abbe number.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 | A16 | A18 | A20 |
|---|---|---|---|---|---|---|---|---|---|---|
| 1 | -4.7669 | 2.0053E-02 | -2.4745E-03 | 3.3756E-04 | 1.6491E-04 | -1.4277E-04 | 5.2908E-05 | -1.1113E-05 | 1.272E-06 | -6.2952E-08 |
| 2 | 16.9523 | -1.5625E-03 | 8.9377E-04 | -1.14E-03 | 9.4728E-04 | -5.0017E-04 | 1.6361E-04 | -3.2204E-05 | 3.4885E-06 | -1.6104E-07 |
| 3 | 57.7746 | -4.9092E-05 | 1.2732E-03 | -3.8304E-04 | 2.7355E-04 | -1.6038E-04 | 6.6193E-05 | -1.6098E-05 | 2.0933E-06 | -1.1234E-07 |
| 4 | 4.8453 | 1.0919E-03 | 1.8973E-03 | -5.4566E-04 | 2.603E-04 | 3.8661E-05 | -9.1217E-05 | 4.4996E-05 | -9.8007E-06 | 8.3863E-07 |
| 5 | 52.8435 | -6.7182E-03 | 3.057E-04 | -2.7803E-04 | -1.3557E-06 | 9.9188E-05 | -7.0109E-05 | 2.2647E-05 | -3.5112E-06 | 1.8961E-07 |
| 6 | 98.9463 | -7.1787E-03 | 1.4876E-03 | -1.6881E-03 | 1.241E-03 | -6.5984E-04 | 2.324E-04 | -5.3934E-05 | 7.4589E-06 | -4.8556E-07 |
| 7 | -49.5 | -1.9667E-02 | 2.377E-03 | -3.1376E-03 | 2.5338E-03 | -1.5075E-03 | 5.9719E-04 | -1.4925E-04 | 2.1078E-05 | -1.2745E-06 |
| 8 | 74.8589 | -1.9543E-02 | 4.6327E-03 | -4.3288E-03 | 2.7936E-03 | -1.2443E-03 | 3.6584E-04 | -6.7167E-05 | 6.9784E-06 | -3.0937E-07 |
| 9 | 33.5964 | -1.5943E-02 | 4.3402E-03 | -1.0753E-03 | 1.1081E-04 | 8.7145E-06 | -4.5804E-06 | 6.3284E-07 | -3.912E-08 | 9.0141E-10 |
| 10 | -96.601 | -1.8587E-02 | 4.4498E-03 | -7.8826E-04 | 8.3383E-05 | -3.7865E-06 | -2.1983E-07 | 4.1641E-08 | -2.2095E-09 | 4.0889E-11 |
| 11 | -3.9098 | -9.7947E-03 | 3.6942E-04 | 8.6053E-05 | -2.6269E-05 | 3.1328E-06 | -2.5312E-07 | 1.4289E-08 | -4.5993E-10 | 6.0651E-12 |
| 12 | 49.5 | 1.405E-03 | -1.7124E-03 | 3.6964E-04 | -4.2906E-05 | 2.6797E-06 | -8.7334E-08 | 1.2868E-09 | -4.601E-12 | -7.5235E-15 |
| 13 | -4.7833 | -2.0301E-02 | 3.1485E-03 | -2.3826E-04 | 1.1172E-05 | -3.4316E-07 | 6.9053E-09 | -8.7262E-11 | 6.2324E-13 | -1.897E-15 |
| 14 | -95.6033 | -1.1502E-02 | 1.4227E-03 | -9.4639E-05 | 3.171E-06 | -2.4818E-08 | -1.9478E-09 | 7.2613E-11 | -1.0264E-12 | 5.3913E-15 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| f | focal length |  | 8.9 | mm | 0.249 | printed | TABLE-US-00007 or the text next to it |

## Printed but not compared

- Other numbers and all plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- The tables were read by a program and not by a person. The lens was only taken because the printed
  focal length follows from the table and real rays on the axis meet at the image plane.
- The patent rounds the indices to two decimals. With 1.517 for 1.52 / 64.2, 1.544 for 1.54 / 55.9,
  1.545 for 1.55 / 56.1, 1.646 for 1.65 / 23.5, 1.667 for 1.67 / 20.4 the focal length is 8.908 mm
  and the rays meet; with the printed ones it is 8.667 mm. These finer indices are those of common
  plastics and glasses with the same Abbe number, our choice.
